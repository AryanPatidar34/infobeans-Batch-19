
'''
UUID = Universally Unique Identifier
A UUID is a unique ID used to identify something.

we can generate IDs like:

550e8400-e29b-41d4-a716-446655440000

The chance of accidentally generating the same UUID with the usual random UUID method is extremely small.

Real-life uses

UUIDs are commonly used for:

User IDs
Order IDs
Transaction IDs
File names
Session IDs
Database records
API request IDs
'''

import uuid
id=uuid.uuid4()
print() #-> uuid4() generates a random UUID.


# covert UUID TO string 
id=uuid.uuid4()
print(id)     
print(type(id))   #-><class 'uuid.UUID'>
print(type(str(id))) # <class 'str'> 


'''
uuid1() generates a UUID based primarily on:

Current time
Computer/network-related information
'''
id=uuid.uuid1()
print(id)   #--> c68f4839-b197-11f1-9038-b5033641124e

'''
6. uuid.uuid3()
What does it do?
uuid3() generates a UUID from:
Namespace + name
using the MD5 hashing algorithm.
Example:'''
import uuid
id = uuid.uuid3(
    uuid.NAMESPACE_DNS,
    "example.com"
)
print(id)



'''
uuid5() works similarly to uuid3(), but uses SHA-1 instead of MD5.
'''
import uuid

id = uuid.uuid5(
    uuid.NAMESPACE_DNS,
    "example.com"
)
print(id)








'''
8. UUID Versions — Easy Comparison
Method	Based on	Beginner importance
uuid1()	Time + system/network information	⭐⭐
uuid3()	Namespace + name + MD5	⭐
uuid4()	Random	⭐⭐⭐⭐⭐
uuid5()	Namespace + name + SHA-1	⭐⭐'''

