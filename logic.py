import sqlite3

class Database_manager:
    def __init__(self,database_name = "veri.db"):
        self.database_name = database_name
        self.create_tables()
    def connection(self):
        return sqlite3.connect(self.database_name)
    def create_tables(self):
        with self.connection() as con:
            cursor = con.cursor()
            cursor.execute("""CREATE TABLE IF NOT EXISTS programlar(
                            sinif TEXT PRIMARY KEY,
                           resim_yolu TEXT)""")
            cursor.execute("""CREATE TABLE IF NOT EXISTS dersler(
                           ders_adi TEXT,
                           ders_aciklamasi TEXT)""")
    def insert_programs(self,sinif,resim_yolu):
        with self.connection() as con:
            cursor = con.cursor()
            cursor.execute("""INSERT INTO programlar(sinif,resim_yolu) VALUES (?,?)""",(sinif,resim_yolu))
            con.commit()

    def insert_classes(self,ders_adi,ders_aciklamasi):
        with self.connection() as con:
            cursor = con.cursor()
            cursor.execute("""INSERT INTO dersler(ders_adi,ders_aciklamasi) VALUES (?,?)""",(ders_adi,ders_aciklamasi))
            con.commit()

    def select_data(self,ders_adi):
        with self.connection() as con:
            cursor = con.cursor()
            cursor.execute("""SELECT ders_aciklamasi FROM dersler WHERE ders_adi =?""",(ders_adi,))
            result = cursor.fetchone()
            return(result[0])

    def select_program(self,sinif):
        with self.connection() as con:
            cursor = con.cursor()
            cursor.execute("""SELECT resim_yolu FROM programlar WHERE sinif =?""",(sinif,))
            result = cursor.fetchone()
            return(result[0])

if __name__ == "__main__":
    db = Database_manager()
