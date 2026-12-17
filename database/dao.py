from database.DB_connect import DBConnect
from model.team import Team


class DAO:
    @staticmethod
    def get_year():
        cnx = DBConnect.get_connection()
        result = []
        cursor = cnx.cursor()
        query = """ SELECT DISTINCT year
                    FROM team
                    WHERE year >= 1980"""
        cursor.execute(query)
        for row in cursor:
            result.append(row)

        cursor.close()
        cnx.close()
        return result

    @staticmethod
    def get_teams(year):
        cnx = DBConnect.get_connection()
        result = []
        cursor = cnx.cursor(dictionary=True)
        query = """SELECT DISTINCT team_code, name 
                 FROM team
                 WHERE year = %s"""
        cursor.execute(query, (year,))
        for row in cursor:
            team = Team(**row)
            result.append(team)
        cursor.close()
        cnx.close()
        return result