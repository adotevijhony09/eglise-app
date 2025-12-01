from db import get_connection

def add_membre(nom, prenom, sexe, telephone, email):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        INSERT INTO membres (nom, prenom, sexe, telephone, email, date_inscription)
        VALUES (%s, %s, %s, %s, %s, NOW())
    """, (nom, prenom, sexe, telephone, email))
    conn.commit()
    conn.close()

def list_membres():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT id, nom, prenom, sexe, telephone, email FROM membres ORDER BY nom")
    rows = cur.fetchall()
    conn.close()
    return rows

def list_roles():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT id, nom_role FROM roles ORDER BY nom_role")
    rows = cur.fetchall()
    conn.close()
    return rows

def update_membre(membre_id, nom, prenom, sexe, telephone, email):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        UPDATE membres
        SET nom=%s, prenom=%s, sexe=%s, telephone=%s, email=%s
        WHERE id=%s
    """, (nom, prenom, sexe, telephone, email, membre_id))
    conn.commit()
    conn.close()

def assign_roles(membre_id, role_ids):
    conn = get_connection()
    cur = conn.cursor()
    for rid in role_ids:
        cur.execute("""
            INSERT INTO membre_roles (membre_id, role_id, date_attribution)
            VALUES (%s, %s, NOW())
        """, (membre_id, rid))
    conn.commit()
    conn.close()

def membres_par_role(role_id):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        SELECT m.id, m.nom, m.prenom, m.telephone, m.email
        FROM membres m
        JOIN membre_roles mr ON m.id = mr.membre_id
        WHERE mr.role_id = %s
        ORDER BY m.nom
    """, (role_id,))
    rows = cur.fetchall()
    conn.close()
    return rows

from db import get_connection

def search_membres(query=None):
    conn = get_connection()
    cursor = conn.cursor()

    sql = """
    SELECT id, nom, prenom, sexe, telephone, email
    FROM membres
    WHERE (%s IS NULL)
       OR nom LIKE %s
       OR prenom LIKE %s
       OR sexe LIKE %s
       OR telephone LIKE %s
       OR email LIKE %s
    """
    like = f"%{query}%" if query else None
    cursor.execute(sql, (query, like, like, like, like, like))
    rows = cursor.fetchall()

    cursor.close()
    conn.close()
    return rows


def delete_membre(membre_id):
    conn = get_connection()
    cur = conn.cursor()
    # Supprimer d'abord les services attribués au membre
    cur.execute("DELETE FROM membre_roles WHERE membre_id=%s", (membre_id,))
    # Puis supprimer le membre lui-même
    cur.execute("DELETE FROM membres WHERE id=%s", (membre_id,))
    conn.commit()
    conn.close()

def search_membres(query=None, nom=None, prenom=None, sexe=None, telephone=None, email=None):
    conn = get_connection()
    cur = conn.cursor()

    sql = "SELECT id, nom, prenom, sexe, telephone, email FROM membres WHERE 1=1"
    params = []

    # Recherche globale (floue sur toutes les colonnes)
    if query:
        sql += " AND (nom LIKE %s OR prenom LIKE %s OR sexe LIKE %s OR telephone LIKE %s OR email LIKE %s)"
        like = f"%{query}%"
        params.extend([like, like, like, like, like])

    # Filtres spécifiques
    if nom:
        sql += " AND nom LIKE %s"
        params.append(f"%{nom}%")
    if prenom:
        sql += " AND prenom LIKE %s"
        params.append(f"%{prenom}%")
    if sexe:
        sql += " AND sexe = %s"
        params.append(sexe)
    if telephone:
        sql += " AND telephone LIKE %s"
        params.append(f"%{telephone}%")
    if email:
        sql += " AND email LIKE %s"
        params.append(f"%{email}%")

    cur.execute(sql, tuple(params))
    rows = cur.fetchall()
    conn.close()
    return rows

def add_role(nom_role):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("INSERT INTO roles (nom_role) VALUES (%s)", (nom_role,))
    conn.commit()
    conn.close()

def delete_role(role_id):
    conn = get_connection()
    cur = conn.cursor()
    # Supprimer d'abord les attributions liées à ce rôle
    cur.execute("DELETE FROM membre_roles WHERE role_id=%s", (role_id,))
    # Puis supprimer le rôle lui-même
    cur.execute("DELETE FROM roles WHERE id=%s", (role_id,))
    conn.commit()
    conn.close()

def list_serviteurs():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        SELECT m.id, m.nom, m.prenom, m.sexe, m.telephone, m.email,
               GROUP_CONCAT(r.nom_role SEPARATOR ', ') AS services
        FROM membres m
        JOIN membre_roles mr ON m.id = mr.membre_id
        JOIN roles r ON mr.role_id = r.id
        GROUP BY m.id, m.nom, m.prenom, m.sexe, m.telephone, m.email
    """)
    rows = cur.fetchall()
    conn.close()
    return rows


