from database.dao import DAO

class Model:
    def __init__(self):
        self.get_anni()

    def get_anni(self):
        anni = DAO.get_year()
        return anni

    def get_squadre(self, year):
        squadre = DAO.get_teams(year)
        return squadre