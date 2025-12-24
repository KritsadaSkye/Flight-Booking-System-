import mysql.connector
from mysql.connector import Error
import math
import csv
import tkinter as tk
from tkinter import ttk, messagebox
import networkx as nx
import matplotlib.pyplot as plt


try:

    connection = mysql.connector.connect(
        host='127.0.0.1',
        database='schedule',
        user='root',
        password='Mysql8139AFK'
    )

    if connection.is_connected():
        db_info = connection.get_server_info()
        print(f"เชื่อมต่อสำเร็จแล้ว! MySQL Server version: {db_info}")

        cursor = connection.cursor()
        sql_query = "SELECT * FROM schedule.new_table"
        cursor.execute(sql_query)
        rows = cursor.fetchall()

        sql_query2 = "SELECT * FROM schedule.new_table2"
        cursor.execute(sql_query2)
        rows2 = cursor.fetchall()

        for row in rows:
            print(row)

        for row in rows2:
            print(row)

except mysql.connector.Error as e:
    print(f"เกิดข้อผิดพลาด: {e}")

def fetch_data(connection):
    try:
        sql_query = "SELECT * FROM new_table2"
        cursor.execute(sql_query)
        rows2 = cursor.fetchall()
        return rows2
    except Error as e:
        print(f"เกิดข้อผิดพลาดในการดึงข้อมูล: {e}")
        return []
    finally:
        cursor.close()

def refresh_display():
        global rows2
        rows2 = fetch_data(connection)
        for row in rows2:
            print(row)
        connection.close()



def readCSV(flight):
    infile = open(file_name, 'r')
    all_list = []
    csv_obj = csv.reader(infile)
    for row in csv_obj:
        all_list.append(row)
    infile.close()
    return all_list



class City:

    def __init__(self,city_Name,city_Time,city_Price,city_Tricket):
        self.city_Name = city_Name
        self.city_Time = city_Time
        self.city_Price = city_Price
        self.city_Tricket = city_Tricket
        self.city_name = []
        self.city_time = []
        self.city_price = []
        self.flight_list = []
        self.flight_List = []
        self.All_time = []
        self.All_price = []
        self.All_tricket = []
        self.amount_tricket = []
        self.count_flight = []
        self.ticket_price = []
        self.All_time = []
        self.split_Alltime = []
        self.list_time = []
        self.B = []

    def input_city(self, city_name):
        self.flight_list = []
        for i in range(len(all_flight)):
            self.city_name = (all_flight[i][self.city_Name].strip())
            self.city_time = (all_flight[i][self.city_Time].strip())
            self.city_price = (eval(all_flight[i][self.city_Price].strip()))
            self.city_tricket = (eval(all_flight[i][self.city_Tricket].strip()))
            if city_name == self.city_name:
                self.flight_list.append([self.city_name, self.city_time, self.city_price, self.city_tricket])
                self.All_time.append([self.city_time])
                self.All_price.append([self.city_price])
                self.All_tricket.append([self.city_tricket])
        self.set_time()
        self.flight_list = self.merge_sort(self.flight_list)
        return self.flight_list

    def set_time(self):
        for j in range(len(self.All_time)):
            time = " ".join(self.All_time[j])
            self.list_time.append(time)
            self.split_Alltime.append(int(self.list_time[j][0:2]))
        self.split_Alltime = self.merge_sort(self.split_Alltime)

    def merge_sort(self, arr):
        if len(arr) <= 1:
            return arr

        mid = len(arr) // 2
        left = self.merge_sort(arr[:mid])
        right = self.merge_sort(arr[mid:])

        return self.merge(left, right)

    def merge(self, left, right):
        sorted_list = []
        i = j = 0

        while i < len(left) and j < len(right):
            if left[i] <= right[j]:
                sorted_list.append(left[i])
                i += 1
            else:
                sorted_list.append(right[j])
                j += 1

        while i < len(left):
            sorted_list.append(left[i])
            i += 1

        while j < len(right):
            sorted_list.append(right[j])
            j += 1

        return sorted_list

    def input_time(self):
        B = input("เวลาที่ต้องการ : ")
        for j in range(len(self.All_time)):
            all_time = "".join(self.All_time[j])
            if B == all_time:
                self.ticket_price = self.All_price[j]
                self.ticket_price = self.ticket_price[0]
                self.amount_tricket = self.All_tricket[j]
                self.amount_tricket = self.amount_tricket[0]
                print("ตั๋วราคา : ",self.ticket_price)
        self.my_tricket()

class GraphVisualization:
    def __init__(self):
        self.visual = []
    def addEdge(self, a, b):
        temp = [a, b]
        self.visual.append(temp)
    def visualize(self):
        G = nx.Graph()
        G.add_edges_from(self.visual)
        nx.draw_networkx(G)
        plt.show()

def insert_data( values):
    """เพิ่มข้อมูลลงในตาราง"""
    try:
        cursor = connection.cursor()
        sql_insert_query = """INSERT INTO new_table2 (firstname,lastname)
                              VALUES ( %s, %s)"""
        print("กำลังเพิ่มข้อมูล:", values)
        cursor.execute(sql_insert_query, values)

        connection.commit()
        print("เพิ่มข้อมูลสำเร็จ:", values)
        global rows2
        rows2 = cursor.fetchall()
        print("ข้อมูลใน rows2 หลังการเพิ่ม:", rows2)
    except mysql.connector.Error as e:
        print(f"เกิดข้อผิดพลาดในการเพิ่มข้อมูล: {e}")

def insert_data2( values2):
    """เพิ่มข้อมูลลงในตาราง"""
    try:
        cursor = connection.cursor()
        sql_insert_query2 = """INSERT INTO new_table (id, firstname, lastname, country)  # แก้ไขชื่อคอลัมน์ให้ตรงกับฐานข้อมูล
                                       VALUES (%s, %s, %s, %s)"""
        print("กำลังเพิ่มข้อมูลลงใน new_table:", values2)
        cursor.execute(sql_insert_query2, values2)

        connection.commit()
        print("เพิ่มข้อมูลสำเร็จ:", values2)
    except mysql.connector.Error as e:
        print(f"เกิดข้อผิดพลาดในการเพิ่มข้อมูล: {e}")

def index():
    indexwindow = tk.Tk()
    indexwindow.title("กรองข้อมูล")
    indexwindow.geometry("400x200")

    tk.Label(indexwindow, text="ID:").grid(row=0, column=0, padx=10, pady=10)

    ID_combo = tk.Entry(indexwindow)  # แยก Entry และ grid
    ID_combo.grid(row=0, column=1, padx=10, pady=10)

    tk.Label(indexwindow, text="ชื่อ:").grid(row=2, column=0, padx=10, pady=10)

    name_combo = tk.Entry(indexwindow)
    name_combo.grid(row=2, column=1, padx=10, pady=10)

    tk.Label(indexwindow, text="สกุล:").grid(row=3, column=0, padx=10, pady=10)

    lastname_combo = tk.Entry(indexwindow)
    lastname_combo.grid(row=3, column=1, padx=10, pady=10)

    ID_list = []
    name_list = []
    lastname_list = []

    def check_information():
        global user_ID
        global user_name
        global user_lastname
        user_ID = int(ID_combo.get())
        user_name = name_combo.get()
        user_lastname = lastname_combo.get()
        print("bbbbbbbbbbb")
        for i in range(len(rows2)):
            ID_list.append(rows2[i][0])
            name_list.append(rows2[i][1])
            lastname_list.append(rows2[i][2])
        print(user_name)
        print(user_ID)
        print(ID_list)

        if (user_ID in ID_list) and (user_name in name_list) and (user_lastname in lastname_list):
            j = ID_list.index(user_ID)

            if ID_list[j]==user_ID and name_list[j] == user_name and lastname_list[j] == user_lastname:
                command()
            else:
                messagebox.showwarning("Warning", "ข้อมูลผิดพลาด")
        else:
            messagebox.showwarning("Warning", "ไม่พบ ID")

    tk.Button(indexwindow, text="login", command=check_information).grid(row=4, column=2, padx=10, pady=10)

    tk.Button(indexwindow, text="Sign up", command=Signup).grid(row=4, column=3, padx=10, pady=10)

    indexwindow.mainloop()

def Signup():
    global row2
    pageSignup = tk.Tk()
    pageSignup.title("Sign up")
    pageSignup.geometry("400x200")

    tk.Label(pageSignup, text="ชื่อ:").grid(row=2, column=0, padx=10, pady=10)

    name_combo = tk.Entry(pageSignup)
    name_combo.grid(row=2, column=1, padx=10, pady=10)
    selected_name = name_combo.get()

    tk.Label(pageSignup, text="สกุล:").grid(row=3, column=0, padx=10, pady=10)

    lastname_combo = tk.Entry(pageSignup)
    lastname_combo.grid(row=3, column=1, padx=10, pady=10)
    selected_lastname = lastname_combo.get


    def apply():
        values_to_insert = (name_combo.get(), lastname_combo.get())
        insert_data(values_to_insert)

        refresh_display()
        slow()

    def slow():
        new_member = []
        print(name_combo.get())
        for row in rows2:
            if name_combo.get() == row[1] and lastname_combo.get() == row[2]:  # เปลี่ยนให้ถูกต้อง
                new_member.append(row)

        if new_member:
            new_ID = new_member[0][0]
            messagebox.showwarning("เรียบร้อย", f"ID ของคุณ : {new_ID}")
        else:
            messagebox.showwarning("ไม่พบข้อมูล", "ไม่พบข้อมูลผู้ใช้ในฐานข้อมูล")

    tk.Button(pageSignup, text="confirm", command=apply).grid(row=4, column=3, padx=10, pady=10)
    pageSignup.mainloop()


def command():
    city_obj = City(0, 1, 2, 3)
    root = tk.Tk()
    root.title("ระบบจองตั๋วเครื่องบิน")
    root.geometry("400x200")

    # Label เมือง
    tk.Label(root, text="เลือกเมือง:").grid(row=0, column=0, padx=10, pady=10)

    city_combo = ttk.Combobox(root, values = list(set([rowcity[0] for rowcity in all_flight])))  # ตั้งค่าจาก all_flight
    city_combo.grid(row=0, column=1, padx=10, pady=10)

    # Label เวลา
    tk.Label(root, text="เลือกเวลา:").grid(row=1, column=0, padx=10, pady=10)

    time_combo = ttk.Combobox(root)
    time_combo.grid(row=1, column=1, padx=10, pady=10)

    # Label จำนวนตั๋ว
    tk.Label(root, text="จำนวนตั๋วที่ต้องการ:").grid(row=2, column=0, padx=10, pady=10)

    ticket_count_combo = ttk.Entry(root)
    ticket_count_combo.grid(row=2, column=1, padx=10, pady=10)

    def show_flights():
        global selected_city
        selected_city = city_combo.get()
        print(f"เมืองที่เลือก: '{selected_city}'")  # พิมพ์ค่าเมืองที่เลือกเพื่อการดีบั๊ก
        if selected_city:
            flight_list = city_obj.input_city(selected_city)
            if city_obj.split_Alltime:
                time_combo.set('')  # รีเซ็ต Combobox ก่อน
                time_combo['values'] = [f"{time:02d}:00" for time in city_obj.split_Alltime]
                time_combo.update_idletasks()  # บังคับให้รีเฟรช Combobox
            else:
                messagebox.showwarning("Warning", "ไม่พบข้อมูลเที่ยวบิน")
        else:
            messagebox.showwarning("Warning", "กรุณาเลือกเมือง")

    def book_ticket():
        selected_time = time_combo.get()
        count_flight = int(ticket_count_combo.get())

        for j in range(len(city_obj.All_time)):
            all_time = "".join(city_obj.All_time[j])
            if selected_time == all_time:
                city_obj.ticket_price = city_obj.All_price[j]
                city_obj.ticket_price = city_obj.ticket_price[0]
                city_obj.amount_tricket = city_obj.All_tricket[j]
                city_obj.amount_tricket = city_obj.amount_tricket[0]
                print("ตั๋วราคา : ",city_obj.ticket_price)
        if selected_time and count_flight:
            if city_obj.amount_tricket >= count_flight:
                total_price = city_obj.ticket_price * count_flight
                messagebox.showinfo("จองตั๋ว", f"จำนวนตั๋ว: {count_flight} \nราคาทั้งหมด: {total_price} บาท")
                values_to_insert2 = (
                user_ID,user_name, user_lastname,selected_city)  # ตรวจสอบให้ค่าตรงตามประเภทข้อมูลในฐานข้อมูล
                insert_data2(values_to_insert2)
            else:
                messagebox.showerror("Error", "จำนวนตั๋วไม่เพียงพอ")
        else:
            messagebox.showwarning("Warning", "กรุณาเลือกเวลาและใส่จำนวนตั๋ว")

        refresh_display()


    tk.Button(root, text="แสดงเที่ยวบิน", command=show_flights).grid(row=0, column=2, padx=10, pady=10)


    tk.Button(root, text="จองตั๋ว", command=book_ticket).grid(row=3, column=1, padx=10, pady=10)

    tk.Button(root, text="ตรวจเที่ยวบินย้อนหลัง", command=check_prevoiusflight).grid(row=3, column=2, padx=10, pady=10)

    root.mainloop()

def check_prevoiusflight():
    countries = []
    G = GraphVisualization()
    global user_ID
    for row in rows:
        print(row)
        print("---------------")
        if user_ID in row:
            countries.append(row[3])
            print(countries)
    for k in range(len(countries)):
        if len(countries) >= 2:
            if len(countries) == k + 1:
                break
            else:
                G.addEdge(countries[k], countries[k + 1])
                print(f"เชื่อมโยงระหว่าง {countries[0]} และ {countries[1]}")
        else:
            messagebox.showwarning("warning","ไม่พบประเทศที่เพียงพอสำหรับการเชื่อมโยง")
            command()
    G.visualize()


if __name__ == "__main__":
    file_name = "text.csv"
    all_flight = readCSV(file_name)
    print("เที่ยวบินทั้งหมด [ชื่อเมือง,เวลา,ราคา] : ", all_flight)
    index()


