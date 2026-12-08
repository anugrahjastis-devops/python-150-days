# Day 02 - Python Variables और Naming Rules

## 1. आज हमने क्या सीखा?

- Variable क्या होता है?
- Variable की जरूरत क्यों पड़ती है?
- Variable कैसे बनाते हैं?
- Assignment Operator (=) क्या है?
- Variable की Value कैसे बदलते हैं?
- एक साथ कई Variables कैसे बनाते हैं?
- एक Value कई Variables को कैसे देते हैं?
- Variable Naming Rules क्या हैं?
- Python Case-Sensitive क्यों है?
- DevOps में Variables का इस्तेमाल।

## 2. Variable क्या होता है?

Variable एक नाम है जिसके जरिए हम Python में किसी Value को इस्तेमाल कर सकते हैं।

उदाहरण:

    server_name = "Production-Server"

यहाँ:
- server_name = Variable का नाम
- = = Assignment Operator
- "Production-Server" = Value

तकनीकी रूप से Python में Variable का नाम किसी Object को Refer करता है।

## 3. Variable की जरूरत क्यों पड़ती है?

मान लो हमें Server का नाम कई बार इस्तेमाल करना है।

हर बार पूरा नाम लिखने के बजाय Variable बना सकते हैं:

    server_name = "Production-Server"
    print(server_name)
    print(server_name)

अगर नाम बदलना हो, तो Variable की Value एक जगह बदलनी होगी।

DevOps में Variables से Server Name, Port, Environment और Configuration जैसी जानकारी रख सकते हैं।

## 4. Assignment Operator (=) क्या है?

Python में = को Assignment Operator कहते हैं।

इसका इस्तेमाल Variable को Value देने के लिए होता है।

उदाहरण:

    server_port = 8080

इसका मतलब है कि server_port नाम को 8080 Value दी गई है।

ध्यान दें:
- = Value Assign करता है।
- == दो Values की तुलना करता है। इसे आगे विस्तार से सीखेंगे।

## 5. Variable की Value बदलना

इसे Reassignment कहते हैं।

    server_status = "Starting"
    print(server_status)

    server_status = "Running"
    print(server_status)

पहले Output में Starting और दूसरे में Running आएगा।

## 6. एक साथ कई Variables बनाना

    server_name, server_port, environment = "Web-Server", 8080, "Production"

    print(server_name)
    print(server_port)
    print(environment)

Python क्रम के अनुसार Values को Variables में Assign करता है।

## 7. एक Value कई Variables को देना

    server1 = server2 = server3 = "Running"

    print(server1)
    print(server2)
    print(server3)

तीनों Variables को एक ही Value दी गई है।

## 8. Variable Naming Rules

### नियम 1: नाम अक्षर या Underscore (_) से शुरू होना चाहिए।

सही:

    server = "Linux"
    _server = "Linux"
    server_name = "Linux"

गलत:

    1server = "Linux"

### नियम 2: नाम के बीच Number आ सकता है।

सही:

    server1 = "Linux"
    server2 = "Ubuntu"

गलत:

    2server = "Linux"

### नियम 3: नाम में Space नहीं होना चाहिए।

गलत:

    server name = "Linux"

सही:

    server_name = "Linux"

### नियम 4: नाम में Hyphen (-) इस्तेमाल नहीं करना चाहिए।

गलत:

    server-name = "Linux"

सही:

    server_name = "Linux"

### नियम 5: Python Keywords को Variable Name नहीं बना सकते।

उदाहरण: if, for, class, while Python के Reserved Keywords हैं।

गलत:

    if = 10

सही:

    if_value = 10

### नियम 6: Python Case-Sensitive है।

    server = "Linux"
    Server = "Ubuntu"
    SERVER = "Windows"

ये तीन अलग-अलग Variables हैं।

## 9. DevOps का Practical उदाहरण

    app_name = "Payment-App"
    server_port = 8080
    environment = "Production"

    print("Application:", app_name)
    print("Port:", server_port)
    print("Environment:", environment)

इस तरह हम Application की Configuration को Variables में रख सकते हैं।

## 10. Variable नाम रखने का अच्छा तरीका

Python में सामान्यतः snake_case का इस्तेमाल किया जाता है।

उदाहरण:

    server_name
    app_name
    server_port
    backup_server
    database_name

नाम ऐसा रखें जिसे पढ़कर समझ आ जाए कि Variable किस जानकारी के लिए है।

## 11. आज की Practical File

day02.py में हमने अभ्यास किया:

- Variable बनाना
- Assignment Operator
- Value बदलना
- Multiple Variables
- एक Value कई Variables को देना
- Case-Sensitive नाम
- DevOps Configuration का उदाहरण

चलाने के लिए:

    python3 Day-02/day02.py

## 12. अभ्यास सूची

- [ ] Variable का मतलब समझा।
- [ ] Assignment Operator समझा।
- [ ] Variable की Value बदली।
- [ ] Multiple Variables बनाए।
- [ ] एक Value कई Variables को दी।
- [ ] Naming Rules समझे।
- [ ] Case-Sensitive Variables चलाए।
- [ ] DevOps Configuration का उदाहरण चलाया।

## 13. GitHub पर Save करना

Repository के मुख्य Folder से:

    git status
    git add Day-02/
    git commit -m "Day 02: Python variables and naming rules"
    git push

## 14. अगला पाठ - Day 3

- Python Data Types
- String
- Integer
- Float
- Boolean
- None
- type() Function

**Day 2 का विषय: Variables, Assignment Operator और Naming Rules।**
