# Day 03 - Python Data Types (डेटा के प्रकार)

## 1. आज हमने क्या सीखा?

आज हमने Python के चार महत्वपूर्ण Data Types सीखे:

1. String (str) - टेक्स्ट या शब्द
2. Integer (int) - पूर्ण संख्या
3. Float (float) - दशमलव वाली संख्या
4. Boolean (bool) - सही या गलत (True या False)

## 2. Data Type क्या होता है?

Data का मतलब जानकारी और Type का मतलब उसका प्रकार है।

Python में हर Value का एक प्रकार होता है। इसे Data Type कहते हैं।

उदाहरण:

    "Ubuntu"
    8080
    75.5
    True

ये अलग-अलग Data Types हैं।

Data Type जानना जरूरी है क्योंकि Python को समझना होता है कि किसी Value के साथ किस तरह का काम किया जा सकता है।

## 3. String (str) क्या होता है?

String का इस्तेमाल टेक्स्ट रखने के लिए होता है।

उदाहरण:

    server_name = "Production-Server"
    app_name = "Payment-App"
    environment = "Production"

String को Single Quotes, Double Quotes या Triple Quotes में लिख सकते हैं।

Double Quotes:

    server_name = "Ubuntu"

Single Quotes:

    server_name = 'Ubuntu'

Triple Quotes:

    message = """Main Python seekh raha hoon
    aur DevOps Automation bhi seekhunga."""

ध्यान दें:

    port = "8080"

यह String है क्योंकि 8080 Quotes के अंदर है।

## 4. Integer (int) क्या होता है?

Integer ऐसी पूर्ण संख्या होती है जिसमें दशमलव नहीं होता।

उदाहरण:

    age = 20
    server_port = 8080
    total_servers = 5
    error_count = 10

Integer के अन्य उदाहरण:

    10
    100
    0
    -5
    8080

## 5. Float (float) क्या होता है?

Float ऐसी संख्या होती है जिसमें दशमलव होता है।

उदाहरण:

    cpu_usage = 75.5
    ram_usage = 62.8
    disk_usage = 80.25

DevOps में Monitoring के दौरान CPU, RAM और Disk Usage जैसी Values दशमलव में हो सकती हैं।

## 6. Boolean (bool) क्या होता है?

Boolean में केवल दो Values होती हैं:

- True = सही या हाँ
- False = गलत या नहीं

उदाहरण:

    server_running = True
    backup_completed = False

ध्यान दें: True और False का पहला अक्षर Capital होना चाहिए।

गलत:

    true
    false

सही:

    True
    False

## 7. चारों Data Types एक साथ

    server_name = "Production-Server"
    server_port = 8080
    cpu_usage = 75.5
    server_running = True

यहाँ:

- server_name = String
- server_port = Integer
- cpu_usage = Float
- server_running = Boolean

## 8. DevOps में Data Types का इस्तेमाल

Server Monitoring का उदाहरण:

    server_name = "Web-Server-01"
    server_port = 8080
    cpu_usage = 78.5
    ram_usage = 65.2
    server_running = True
    backup_completed = False

इसमें:

- Server Name = String
- Server Port = Integer
- CPU Usage = Float
- RAM Usage = Float
- Server Running = Boolean
- Backup Completed = Boolean

इसी तरह की Values Python Automation, AWS Scripts, Monitoring और API Responses में काम आती हैं।

## 9. आज की Practical File

day03.py में हमने अभ्यास किया:

- String Values
- Integer Values
- Float Values
- Boolean Values
- चारों Data Types को एक साथ इस्तेमाल करना
- Quotes के अंदर और बाहर लिखी संख्या का अंतर
- DevOps Server Information का उदाहरण

चलाने के लिए:

    python3 Day-03/day03.py

## 10. अभ्यास सूची

- [ ] String समझा और Code चलाया।
- [ ] Integer समझा और Code चलाया।
- [ ] Float समझा और Code चलाया।
- [ ] Boolean समझा और Code चलाया।
- [ ] True और False की सही Spelling समझी।
- [ ] चारों Data Types एक Program में इस्तेमाल किए।
- [ ] DevOps Server का उदाहरण चलाया।

## 11. GitHub पर Save करना

Repository के मुख्य Folder से:

    git status
    git add Day-03/
    git commit -m "Day 03: Python data types"
    git push

अगर Push Reject हो जाए, तो Force Push न करें। पहले Error का Output जाँचें।

## 12. अगला पाठ - Day 4

- Type Conversion
- int()
- float()
- str()
- bool()
- type() Function

Day 3 का विषय: String, Integer, Float और Boolean।
