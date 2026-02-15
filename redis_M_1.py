import redis, time, multiprocessing
from redis.exceptions import ConnectionError, TimeoutError


def connection():
    r = redis.Redis(
        host="127.0.0.1",
        port=6379,
        decode_responses=True,
        socket_timeout=2
    )
    try:
        r.ping()
        print("the connection is succesfully")
        return r

    except ConnectionError:
        print("the connection is Error and has problem")
    
    except TimeoutError:
        print("the time for test connection is finish")

    except Exception as e:
        print(f"the Error is : {e}")
    


r = connection()


# if r:
#     r.set("Message", "Hello world")
#     print(r.get("Message"))
#     r.set("name", "Amir")
#     r.set("family", "khani")
#     r.set("name_1", "poori")
#     print(r.delete("Message"))
#     print(r.get("Message"))
#     print(r.get("name"))
#     print(r.exists("Message"))
#     print(r.exists("Message", "name", "salam"))
#     print(r.expire("name_1", 5))
#     # time.sleep(6)
#     print(r.get("name_1"))
#     r.setex("name_2", 5, "Ali")
#     r.persist("name_2")            # این میدونی میاد اون تاریخ انقضایی که گذاشتیم رو کنسل میکنه همین 
#     # time.sleep(6) 
#     print(r.get("name_2"))
#     print(r.randomkey())         # میاد خودش برامون کلید رندوم میسازه همین 
#     print(r.rename("name", "username"))              # باهاش میاییم تغییر اسم کلید رو میدیم 

#     print(r.append("name_2", " Akbari"))       # اینجا میاد تعداد کاراکتر هارو نشون میده 
#     print(r.get("name_2"))
#     r.set("age", 18)
#     print(r.decr("age"))
#     print(r.incr("age"))
#     print(r.decrby("age", 5))
#     print(r.incrby("age", 5))
#     print(r.getrange("name_2", 0, 4))
#     print(r.getrange("name_2", 0, -1))
#     print(r.getset("name", "fati"))
#     print(r.get("name"))
#     print(r.incrbyfloat("age", 2.54))                # اضافه کردن اعشاری ها 
#     print(r.get("age"))

#     print(r.mget("name", "age", "name_2"))

#     r.mset({
#         "name_3" : "Soheil",
#         "education" : "student"
#     })

#     print(r.mget("name_3", "education")) 



#     # print(r.lpush("names", "ahmad", "hosein"))           # برای ال پوش ما دیکه گت نداریم و محبوریم دیکه از این استفاده کنیم همین یعنی ال رنج

#     # print(r.lrange("names", 0, -1))                             # یعنی از اول تا اخرش


#     # r.lpushx("names", "feri")                      # برای اینکه بعدا اکه بخواهیم اضافه کنیم همین دیکه 

#     print(r.lrange("names", 0, -1))

#     print(r.lindex("names", 1))

#     print(r.lpos("names", "feri"))              # برای پیدا کردن موقعیت ایندکس اون        # یعنی همون ایندکس اون چند هستش 

#     # print(r.linsert("names", "after", "ahmad", "jendeh"))

#     print(r.lrange("names", 0, -1))

#     print(r.llen("names"))

#     print(r.lpop("names"))

#     # print(r.lset("names", 2, "jhone"))           # میاد به جای اون ایندکس که ما گفتیم اون چیزی که میخواهیم رو قرار میده همین 

#     print(r.lrange("names", 0, -1))

#     print(r.ltrim("names", 2, 5))          # میادش خوب از ایندکس 2 تا 5 رو نکه میداره بعد دیکه هر جی داره رو پاک میکنه همین 

#     print(r.lrange("names", 0, -1))                          # lpush, rpush, rpop, lpop  فقط اینا برای این هستن منظوز سمت چت یا زاست هست بقیه به معنی لیست هستش همین 


#     print(r.rpoplpush("names", "name"))     # هر دفعه که بزنی میاد خوب از این دونه به دونه میریزه تو این فهمیدی حله 






# if r:
    
#     r.hset("user_1", mapping={
#         "name" : "Amir",
#         "education" : "student",
#         "city" : "Qom",
#         "age" : 20
#     })

#     print(r.hgetall("user_1"))

#     print(r.hmget("user_1", "name", "city"))

#     result = r.hdel("user_1", "education")
#     print(result)

#     print(r.hgetall("user_1"))

#     print(r.hexists("user_1", "name"))

#     result_1 = r.hincrby("user_1", "age", 3)          # برای کم کردن اون دیکه نمیخواد که کنی فقط کنار عدد یه علامت منفی بزار همین و تمام 
#     print(r.hgetall("user_1"))

#     print(r.hkeys("user_1"))
#     print(r.hvals("user_1"))

     
#     print(r.hlen("user_1"))

#     r.hset("user_1", mapping={
#         "speed" : 10
#     })

#     print(r.hgetall("user_1"))

#     print(r.hsetnx("user_1", "speed", 121))      

#     print(r.hset("user_1", "speed", 15))                # اینحا در اصل اومدیم که اوور راید کردیم همین و هیج یعنی تعییر یا ویرایش کردیم اون رو 


#     print(r.hgetall("user_1"))











# if r:


#       r.sadd("nums", 1, 2, 3, 4, 5, 6, 7, 8, 9, 10)                       # تو این ست ها خوب تکرار رو ذخیره نمیکنه اصلا ولی ترتیب اصلا براش مهم نیست 

#       print(r.smembers("nums"))

#       r.sadd("nums_2", "amir", "keivan", "hosein", "soheil", "amir")
#       print(r.smembers("nums_2"))                                            # تو اینا دیکه خوب تکراری نمیزاره بره خوب فهمیدی 


#       print(r.scard("nums"))               # تعداد چیزهایی که توش هست رو نشون میده همین 


#       print(r.sismember("nums_2", "amir"))

#     #   print(r.spop("nums_2", 3))                           # ببین این به صورت رندوم میاد و به تعدادی که گفتی پاک میکنه و اون هایی که خودش پاک کرده رو میاد ریترن یا چاپ میکنه 

#     #   r.sadd("nums_2", "keivan", "soheil", "hosein")

#       print(r.srandmember("nums_2", 4))                 #   این خوب میاد به صورت رندوم خوب فقط به تعدادی که گفتی برامون ریترن یا همون چاپ میکنه 
       


#       print(r.srem("nums_2", "keivan"))

#       r.sadd("nums_2", "keivan")


#       r.sadd("nums_3", "amir", "soheil", "fati", "reihan", "javad")

#       print(r.sdiff("nums_2", "nums_3"))                       # A-B
      
#       print(r.sinter("nums_2", "nums_3"))                    # A اشتراک  B 


#       print(r.sunion("num_2", "num_3"))











# if r:


#     r.zadd("class", {"amir":12, "ali":15, "fati":18})
#     print(r.zrange("class", 0, -1, withscores=True))

#     print(r.zcard("class"))

#     print(r.zcount("class", 15, 18))                # با این خوب بدون که میایی مثلا میکی تو این رنج اسکور چند تا داریم 

#     print(r.zincrby("class", 5, "amir"))                    #کنار عدد منفی هم بزاریم که کم هم میشه 

#     print(r.zpopmax("class"))                # اونی که برای ما بیشترین مقدار رو داره رو اصلا پاک میکنه  
 
#     print(r.zpopmin("class"))

#     print(r.zadd("class", {"fati":14, 
#                            "zahra":19, "javad":12,
#                            "matin":13, "amir":15}))
#     print(r.zrange("class", 0, -1, withscores=True))

#     print(r.zrank("class", "amir"))                    # میکه ایندکس چند هستش این 

#                                         # فقط توی این زد ها که برای سورت بای هست خوب که ما باهاش خوب میاییم و موقع اضافه کردن هر ولیو باید یک اسکور هم بهش بدیم همین  
#     print(r.zscore("class", "amir"))

#     print(r.zrevrange("class", 0, -1, withscores=True))                   # ببین این مثل رنح هست فقط این از بزرک به کوچک میده ولی  رنج خالی از کوچک به بزرک بود 


    
 
     


# if r:

#     print(r.pfadd("red", "amir", "jack", "anna"))

#     print(r.pfcount("red"))                                 # اینم تکراری هارو فقط یکبار نشون میده یعنی فقط یبار قبول میکنه همین و تمام عین همون زد و اس ها که بود 

#     print(r.pfadd("red_1", "fati", "javad", "sajjad", "reza"))
#                  # این به ما خود ممبر هارو نشون نمیده و فقط در همین حد هستش که تعداد ممبر و این هارو نشون میده فقط در همین حد و تمام 

#     print(r.pfmerge("red_2", "red", "red_1"))
#     print(r.pfcount("red_2"))






# if r:


#     pubsub = r.pubsub()
#     pubsub.psubscribe("g*")
#     pubsub.subscribe("chat")
#     pubsub.subscribe("group")
#     # pubsub.unsubscribe("group_1")        # ببین مثلا دیکه به این اصلا گوش نمیده و به این اصلا کار نداره 

#     print("wating for message")

    
#     for msg in pubsub.listen():
#         if msg["type"] == "message":
#             print("Received", msg["data"])








# if r:

#     pipe = r.pipeline(transaction=True) 

#     print(pipe.set("a", 10))
#     print(pipe.set("b",30))                           # پس به این میکن ترنسکشن 
#     print(pipe.incr("a"))                               # هر موقع خواستی بفهمی این جیه یاد کاری که دم عابر بانک برای دریافت پول میکنی مراحلی انحام میدی بیوفت همین
#     print(pipe.incrby("b", 5))                         # این مثل یه تراکنش میمونه فهمیدی 
#     print(pipe.decrby("a", 2))
#     print(pipe.get("a"))
#     print(pipe.get("b"))
    

#     result = pipe.execute()

#     print(result)




if r: 

    print(r.set("depar", "ali"))
    r.bgsave()                             # این همونه که در دیسک میاد ذخیره مبشه همین 
    print(r.get("depar"))
    print(r.config_get("dir"))             # میکه این فایل که ما ذخیره کردیم الان کجاست دقیقا یعنی جایی که باید ذخیره بشه 

    print(r.dbsize())




   














