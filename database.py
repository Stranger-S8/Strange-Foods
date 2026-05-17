import mysql.connector
from mysql.connector import Error
from abc import ABC, abstractmethod
import datetime as dt
import hashlib

class Database:
    def __init__(self):
        try:
            self.__mydb = mysql.connector.connect(
                host="localhost",
                user="Stranger0556",
                password="zeeshan0556R",
                database="foodordersystem"
            )
            if self.__mydb.is_connected():
                print("Connected To the Database")
        except Error as e:
            print(f"Error Connecting to the Database: {e}")
            self.__mydb = None

    def execute_query(self, query, params=None):
        try:
            cursor = self.__mydb.cursor()
            cursor.execute(query, params)
            self.__mydb.commit()
        except Error as e:
            print(f"Error Executing Query: {e}")
        finally:
            cursor.close()

    def fetch_result(self, query, params=None):
        try:
            cursor = self.__mydb.cursor()
            cursor.execute(query, params)
            result = cursor.fetchall()
            return result
        except Error as e:
            print(f"Error Fetching Data: {e}")
        finally:
            cursor.close()
    
    def username_exists(self, username):
        try:
            cursor = self.__mydb.cursor()
            query = "SELECT COUNT(*) FROM users WHERE username=%s"
            cursor.execute(query, (username,))
            result = cursor.fetchone()
            return result[0] > 0 
        except Error as e:
            print(f"Error Checking Username: {e}")
            return False
        finally:
            cursor.close()

    def close_connection(self):
        if self.__mydb and self.__mydb.is_connected():
            self.__mydb.close()
            print("Connection to the Database Closed")

class User(ABC):
    def __init__(self):
        self._username = ""
        self._password = ""

    @abstractmethod
    def menu(self, db):
        pass

    def hash_password(self, password):
        return hashlib.sha256(password.encode()).hexdigest()

class RegularUser(User):
    def __init__(self):
        super().__init__()
        self._phone = ""
        self._email = ""
        self.userid = None

    def register_user(self, db,username,password,phone,email):
        self._username = username
        self._password = self.hash_password(password)
        self._phone = phone
        self._email = email
                
        query = """
        INSERT INTO users (username, password, phone, email) 
        VALUES (%s, %s, %s, %s)
        """
        params = (self._username, self._password, self._phone, self._email)
        db.execute_query(query, params)

    def login(self, db,username,password):
            self._username=username
            self._password = self.hash_password(password)

            query = """SELECT id FROM users 
                       WHERE username=%s
                       AND password=%s"""
            params = (self._username,self._password)
            result = db.fetch_result(query, params)
            if result:
                self.userid = result[0][0]
                print(self.userid)
                return True
            else:
                return False

    def viewMenu(self, db):
        query = "SELECT * FROM menus"
        result = db.fetch_result(query)

        if result:
            for row in result:
                print(row)
        else:
            print("No menus available")

    def placeOrder(self, db,menu_id,quantity,payment_method):

        order_date = dt.datetime.now().date()
        order_time = dt.datetime.now().time().strftime("%I:%M:%S %p")

        order_query = """INSERT INTO orders (user_id, order_date, order_time)
                         VALUES (%s, %s, %s)"""
        order_params = (self.userid, order_date, order_time)
        db.execute_query(order_query, order_params)

        order_id_query = """SELECT id FROM orders 
                            WHERE user_id=%s AND order_date=%s AND order_time=%s"""
        res = db.fetch_result(order_id_query, order_params)
         
        if res:
            order_id = res[0][0]
            item_params = (order_id, menu_id, quantity)
            order_item_query = """INSERT INTO orderitems (order_id, menu_id, quantity)
                                  VALUES (%s, %s, %s)"""
            db.execute_query(order_item_query, item_params)
            
            transaction_params = (order_id, payment_method, order_date)
            transaction_query = """INSERT INTO transactions (order_id, payment_method, transaction_date)
                                   VALUES (%s, %s, %s)"""
            db.execute_query(transaction_query, transaction_params)
            print("Order Placed Successfully")
        else:
            print("Error Placing Order")

    def menu(self, db):
        pass

class Admin(User):
    def __init__(self):
        super().__init__()

    def login(self, db,username,password):
            self._username=username
            self._password= password

            query = """SELECT * FROM admins 
                       WHERE username=%s
                       AND password=%s"""
            params = (self._username,self._password)
            result = db.fetch_result(query, params)
            if result:
                return True
            else:
                return False

    def viewRestaurants(self, db):
        query = "SELECT * FROM restaurants"
        result = db.fetch_result(query)
        if result:
            return result
        else:
            return        
    def addRestaurants(self, db,name,address):        
        params = (name, address)
        query = """INSERT INTO restaurants (name, address)
                   VALUES (%s, %s)"""
        db.execute_query(query, params)
        print("Restaurant Added Successfully")
    
    def viewMenu(self, db):
        query = "SELECT id,item_name,price FROM menus"
        result = db.fetch_result(query)
        if result:
            return result
        else:
            return
    
    def viewIcon(self, db):
        query = "SELECT id,item_name,price,image_path FROM menus"
        result = db.fetch_result(query)
        if result:
            return result
        else:
            return
    
    def addMenu(self, db,name,price,path):
        query = """INSERT INTO menus (item_name, price,image_path)
                   VALUES (%s, %s,%s)"""
        
        params = (name, price,path)

        db.execute_query(query, params)
        print("Item Added Successfully")
    
    def viewUsers(self, db):
        query = "SELECT * FROM users"
        result = db.fetch_result(query)

        if result:
            return result
        else:
            return
    
    def viewOrder(self, db):
        query = """SELECT transactions.order_id, transactions.payment_method, 
                          orders.order_date, orders.order_time, orders.user_id
                   FROM orders
                   JOIN transactions ON orders.id = transactions.order_id"""
        result = db.fetch_result(query)
        
        if result:
            return result
        else:
            return
    
    def delete(self, db,table,id):
        self.viewRestaurants(db)
        query = f"DELETE FROM {table} WHERE id=%s"
        params = (id,)

        db.execute_query(query, params)

    def last(self,db,name):
        lastid=db.fetch_result(f"SELECT MAX(id) FROM {name}")
        if lastid:
            return lastid
        else:
            return 1
    
    def Search(self,db,table,id):
        if table=="users":
            result=db.fetch_result(f"SELECT id,username,phone,email from {table} where id={id}")
        elif table=="menus":
            result=db.fetch_result(f"SELECT id,item_name,price from {table} where id={id}")
        else:
            result=db.fetch_result(f"SELECT*from {table} where id={id}")

        if result:
            return result
        else:
            return

    def menu(self, db):
        pass
       
