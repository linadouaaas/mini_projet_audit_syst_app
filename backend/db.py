"""Petite base SQLite : historique des exécutions et de leurs événements."""
import sqlite3
import threading
import time
from contextlib import closing

import audit_common as c

DB = c.ROOT / "web_data" / "web.db"
_lock = threading.Lock()


def _ouvrir():
    DB.parent.mkdir(exist_ok=True)
    cx = sqlite3.connect(DB, timeout=30)
    cx.row_factory = sqlite3.Row
    return cx


def q(sql, args=()):
    """Lecture : renvoie une liste de dictionnaires."""
    with _lock, closing(_ouvrir()) as cx:
        return [dict(r) for r in cx.execute(sql, args).fetchall()]


def x(sql, args=()):
    """Écriture : renvoie l'identifiant de la dernière ligne insérée."""
    with _lock, closing(_ouvrir()) as cx:
        cur = cx.execute(sql, args)
        cx.commit()
        return cur.lastrowid


def init():
    x("""CREATE TABLE IF NOT EXISTS runs(
        id TEXT PRIMARY KEY, kind TEXT, framework TEXT, variante TEXT, config TEXT,
        repetitions INTEGER, model TEXT, status TEXT, created REAL, started REAL,
        finished REAL, duration REAL, report TEXT, score TEXT, error TEXT)""")
    x("""CREATE TABLE IF NOT EXISTS events(
        id INTEGER PRIMARY KEY AUTOINCREMENT, run_id TEXT, ts REAL, type TEXT, data TEXT)""")
    x("CREATE INDEX IF NOT EXISTS ev_run ON events(run_id, id)")
    if "dataset" not in [r["name"] for r in q("PRAGMA table_info(runs)")]:  # base créée avant les jeux de données
        x("ALTER TABLE runs ADD COLUMN dataset TEXT")
        x("UPDATE runs SET dataset = CASE WHEN config LIKE '%.xml' OR config IS NULL THEN 'opnsense' ELSE 'cisco' END")
    # Une exécution restée « en cours » après un arrêt du serveur est marquée interrompue
    x("UPDATE runs SET status='failed', error='Interrompu : le serveur a été arrêté', finished=? "
      "WHERE status IN ('running','queued')", (time.time(),))
