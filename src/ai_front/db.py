"""Databases connections.

This module provides functionalities to build secure conecctions to databases.
Currently, only supports Oracle and configuring the secrets with environment 
variables.

Functions
---------
get_engine
    Function to create the engine to production database.
"""

import os
import sys

import oracledb
import sqlalchemy

STD_PRD = os.environ["DB_USER"]
STD_PRD_PASS = os.environ["DB_PASSWORD"]
STD_PRD_DSN = f"{os.environ.get('DB_DATABASE')}/{os.environ.get('DB_HOST')}"


def get_engine() -> sqlalchemy.Engine:
    """Creates the Orecle connection engine.
        
    This functions build the connection to Oracle database using `oracledb` as 
    backend for SQLAlchemy.

    This function must be used as interaction gate with the database with the 
    engine object (`Engine`).

    Returns
    -------
    sqlalchemy.Engine
        Connection engine.

    Raises
    ------
    KeyError
        If a environment variable is missing (`DB_USER`,
        `DB_PASSWORD`, `DB_DATABASE`, `DB_HOST`).

    sqlalchemy.exc.SQLAlchemyError
        Some error from SQLAlchemy when building the engine.

    Notes
    -----
    The function ensure `oracledb` instead of legacy `cx_Oracle` as the `cx_Oracle` to 
    prevent compatibility problems with `oracle+oracledb` dialect with SQLAlchemy.

    Examples
    --------
    >>> engine = get_engine()
    >>> with engine.connect() as conn:
    ...     result = conn.execute(text("SELECT * FROM employers"))
    ...     for row in result:
    ...         print(row)
    """
    oracledb.version = "8.3.0"
    sys.modules["cx_Oracle"] = oracledb
    engine = sqlalchemy.create_engine(
        "oracle://:@",
        connect_args={"user": STD_PRD, "password": STD_PRD_PASS, "dsn": STD_PRD_DSN},
    )
    return engine
              