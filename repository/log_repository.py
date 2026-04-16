from db_config import get_db_connection

def get_daily_activity_report():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("""
        SELECT DATE(changed_at) AS log_date,
               COUNT(*) AS total_changes
        FROM order_log
        GROUP BY DATE(changed_at)
        ORDER BY log_date DESC
    """)

    result = cursor.fetchall()
    cursor.close()
    conn.close()
    return result


def get_detailed_logs():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("""
        SELECT 
            log_id,
            order_id,
            action,
            old_status,
            new_status,
            DATE_FORMAT(changed_at, '%Y-%m-%d %H:%i:%s') AS changed_at
        FROM order_log
        ORDER BY changed_at DESC
    """)

    result = cursor.fetchall()
    cursor.close()
    conn.close()
    return result