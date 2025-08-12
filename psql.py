import psycopg2
con = psycopg2.connect(database = 'people' ,user = 'compain', password='1234', host = 'localhost',port = '5432')
con.autocommit = True
cur = con.cursor()

from text import users

# cur.execute("create table peoples(login varchar, name varchar,email varchar, phone_number varchar,country varchar, adress varchar,followers int, possition varchar, role varchar,job varchar, password varchar)" )

# cur.executemany('insert into peoples(login, name, email, phone_number, country, adress, followers, possition, role, job, password) values(%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)', users)


# Посчитайте количество записей
# cur.execute('select count(*) from peoples')
# print(cur.fetchall())

# Сколько followerОВ у самого знаменитого пользователя
# cur.execute('select max(followers) from peoples')
# print(cur.fetchall())

# Напишите запрос, который выводит всю информацию самого знаменитого пользователя
# cur.execute('select * from peoples where followers = (select max(followers) from peoples)')
# print(cur.fetchall())

# Найдите среднее количество подписчиков
# cur.execute('select avg(followers) from peoples')
# print(cur.fetchall())


# Отсортируйте всех пользователей по логину
# cur.execute('select * from peoples order by login')
# print(cur.fetchall())

# Отсортируйте всех пользователей по стране
# cur.execute('select * from peoples order by country')
# print(cur.fetchall())

# Отсортируйте всех пользователей по email
# cur.execute('select * from peoples order by email')
# print(cur.fetchall())


# Напишите запрос,который выводит id из колонки пользователей и имя из колонки clients
#  не понял что делать, так как нет таких столбцов

# Напишите запрос,который выводит всё о пользователе, чей логин содержит as, cg, si, am, qwe, er, ka, an

# cur.execute("select * from peoples where name like '%as%' or name like '%cg%' or name like '%si%' "
# "or name like '%am%' or name like '%qwe%' or name like '%er%' or name like '%ka%' or name like '%an%'")
# print(cur.fetchall())


# Напишите запрос,который выводит всё о пользователе, чей логин заканчивается на lol, kan, ck, ie. ig
# cur.execute("select * from peoples where name like '%lol' or name like '%kan' or name like '%ck' "
# "or name like '%ie' or name like '%ig'")
# print(cur.fetchall())


# Напишите запрос, который выводит всё о пользователе, чей логин начинается на a, b, c, d, M, D, A
# cur.execute("select * from peoples where name like 'a%' or name like 'b%' or name like 'c%' "
# "or name like 'd%' or name like 'M%' or name like 'D%' or name like 'A%'")
# print(cur.fetchall())


# Как зовут самого знаменитого Сеньор Программиста(Senior Programmer) из Израиля(Israel)?
# cur.execute("select name from peoples where role = 'Senior Programmer' and country = 'Israel'")
# print(cur.fetchall())

# Выведите на экран всех пользователей у кого пустая почта.
# cur.execute("select name from peoples where email =''")
# print(cur.fetchall())

# Посчитайте сколько пользователей у которых нет email живут на Chui.
# cur.execute("select count(*) from peoples where email ='' and adress = '%Chui%' ")
# print(cur.fetchall())

# Покажите имена и номера телефонов всех людей которые работают как Web Developer
# cur.execute("select name,phone_number from peoples where job = 'Web Developer'")
# print(cur.fetchall())

# У всех пользователей у которых почта ровняется False обновите почту на user@gmail.com.
# cur.execute("update peoples set email = 'user@gmail.com' where email = ''")

# Узнайте из каких стран люди которые не имею работы(Unemployed).
# cur.execute("select name from peoples where job = 'Unemployed'")
# print(cur.fetchall())

# Везде где номер телефона начинается с 000 замените его любой РЕАЛЬНЫЙ номер в формате столбца phone_number.
# cur.execute("update peoples set phone_number = '996' || SUBSTRING(phone_number FROM 4) where phone_number like '000%'")

# 12345, user123б, qwerty считается лёгкими паролями у каждого пользователя у кого лёгкий
# пароль удалите из Базы Данных.
# cur.execute("delete from peoples where password in ('12345', 'user123б', 'qwerty')")


# Выведите на экран email всех .NET Developer разработчиков и отсортируйте их по Имени.
# cur.execute("select email from peoples where possition = '.NET Developer' order by name")
# print(cur.fetchall())

con.close()
cur.close()