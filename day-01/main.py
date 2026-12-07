#!/usr/bin/env bash
set -e

# Day 1 ka folder banana
mkdir -p Day-01

# Python ki file banana
cat > Day-01/day01.py <<'PY'
# ==========================================
# DAY 01 - PYTHON KA PARICHAY
# Vishay: Pehla program aur print() function
# ==========================================

# Udaharan 1: Pehla Python program
print("Namaste Duniya")

# Udaharan 2: Sankhya print karna
print(100)

# Udaharan 3: Ek saath kai values print karna
print("Python", "Linux", "DevOps")

# Udaharan 4: sep ka istemal
print("Python", "Linux", "DevOps", sep="-")

# Udaharan 5: end ka istemal
print("Namaste", end=" ")
print("Duniya")

# Udaharan 6: Khali line print karna
print()

# Udaharan 7: DevOps ke liye Python seekhna
print("Main DevOps ke liye Python seekh raha hoon")

# Udaharan 8: Alag-alag lines par output
print("Day 1")
print("Python ka parichay")
print("Pehla program poora hua")
PY

# Hindi mein poore notes banana
cat > Day-01/README.md <<'MD'
# Day 01 - Python का परिचय

## 1. आज हमने क्या-क्या सीखा?

आज हमने ये विषय सीखे:

- Python क्या है?
- Python का इस्तेमाल कहाँ होता है?
- Ubuntu/Linux में Python की जाँच कैसे करते हैं?
- Python को Interactive Mode में कैसे चलाते हैं?
- Python की फाइल कैसे बनाते और चलाते हैं?
- print() function क्या है?
- sep और end का इस्तेमाल
- Python में Comments क्या होते हैं?
- Python की सामान्य गलतियाँ (Errors)

## 2. Python क्या है?

Python एक High-Level और General-Purpose Programming Language है।

High-Level का मतलब है कि Python की भाषा इंसानों के समझने के अपेक्षाकृत करीब होती है।

General-Purpose का मतलब है कि इसका इस्तेमाल अलग-अलग प्रकार के कामों के लिए किया जा सकता है।

Python का इस्तेमाल इन कामों में होता है:

- Automation: बार-बार होने वाले काम अपने आप करवाना।
- DevOps: सॉफ्टवेयर और Infrastructure से जुड़े काम आसान बनाना।
- Cloud Engineering: Cloud सेवाओं के साथ काम करना।
- System Administration: कंप्यूटर और सर्वर को मैनेज करना।
- API Interaction: अलग-अलग सॉफ्टवेयर के बीच जानकारी भेजना और लेना।
- Testing: सॉफ्टवेयर की जाँच करना।
- Scripting: छोटे प्रोग्राम लिखकर काम करवाना।

DevOps में Python का मुख्य फायदा यह है कि इससे बार-बार किए जाने वाले कामों को Automate किया जा सकता है।

## 3. Python प्रोग्राम कैसे चलता है?

Python की कोड वाली फाइल का Extension सामान्यतः .py होता है।

उदाहरण:

day01.py

हम यहाँ CPython नाम के सामान्य Python Implementation की बात कर रहे हैं।

जब हम Python की फाइल चलाते हैं, तो CPython Source Code को Bytecode में बदलता है। इसके बाद Python Virtual Machine (PVM) उस Bytecode को Execute करती है।

आसान भाषा में:

Python Code → Bytecode → Python Virtual Machine → Output

## 4. Ubuntu/Linux में Python की जाँच कैसे करें?

सबसे पहले Python का Version देखने के लिए यह Command चलाएँ:

    python3 --version

यह बताएगा कि आपके सिस्टम में Python का कौन-सा Version Install है।

Python कहाँ Install है, यह देखने के लिए:

    which python3

Python सही चल रहा है या नहीं, यह जाँचने के लिए:

    python3 -c 'print("Python sahi chal raha hai")'

## 5. Interactive Mode क्या है?

Interactive Mode में हम Python के Commands सीधे Terminal में लिख सकते हैं।

इसे खोलने के लिए:

    python3

अब यह Command लिखें:

    print("Namaste Duniya")

Output:

    Namaste Duniya

Interactive Mode से बाहर आने के लिए:

    exit()

या Ctrl + D दबाएँ।

## 6. Python की फाइल कैसे बनाएँ और चलाएँ?

सबसे पहले Day-01 नाम का Folder बनाएँ:

    mkdir -p Day-01

उस Folder में जाएँ:

    cd Day-01

अब Python की फाइल बनाएँ:

    nano day01.py

इसमें लिखें:

    print("Namaste Duniya")

फाइल Save करने के लिए:

- Ctrl + O दबाएँ।
- Enter दबाएँ।
- Ctrl + X दबाएँ।

अब Python की फाइल चलाएँ:

    python3 day01.py

Output:

    Namaste Duniya

## 7. print() क्या है?

print() Python का एक Built-in Function है।

Built-in Function का मतलब है कि यह Python में पहले से उपलब्ध होता है। हमें इसे अलग से बनाने की जरूरत नहीं होती।

print() का काम स्क्रीन या Terminal पर Output दिखाना है।

उदाहरण:

    print("Namaste Duniya")

Output:

    Namaste Duniya

यहाँ:

- print = Output दिखाने वाला Function
- () = इनके अंदर वह जानकारी लिखते हैं जिसे दिखाना है।
- "Namaste Duniya" = वह Text जिसे दिखाना है।

संख्या दिखाने के लिए:

    print(100)

Output:

    100

एक साथ कई Values दिखाने के लिए:

    print("Python", "Linux", "DevOps")

Output:

    Python Linux DevOps

## 8. sep क्या है?

sep का पूरा नाम Separator है।

इसका काम print() में दी गई अलग-अलग Values के बीच लगने वाले चिन्ह या Text को बदलना है।

उदाहरण:

    print("Python", "Linux", "DevOps", sep="-")

Output:

    Python-Linux-DevOps

यहाँ sep="-" का मतलब है कि हर Value के बीच - का चिन्ह लगाया जाए।

एक और उदाहरण:

    print("2026", "12", "07", sep="/")

Output:

    2026/12/07

अगर हम sep नहीं लिखते, तो Python सामान्य रूप से Values के बीच एक Space लगाता है।

## 9. end क्या है?

जब हम print() चलाते हैं, तो सामान्य रूप से उसका Output अगली Line में चला जाता है।

end Parameter यह बदलता है कि print() के आखिर में क्या लगाया जाए।

उदाहरण:

    print("Namaste", end=" ")
    print("Duniya")

Output:

    Namaste Duniya

यहाँ end=" " का मतलब है कि पहली print() के बाद नई Line शुरू करने के बजाय एक Space लगाया जाए।

अगर end=" " नहीं लिखेंगे, तो दोनों print() का Output अलग-अलग Lines में आएगा।

## 10. खाली Line कैसे दिखाएँ?

अगर हमें दो Outputs के बीच खाली Line दिखानी हो, तो केवल print() लिख सकते हैं।

उदाहरण:

    print("Pehli Line")
    print()
    print("Doosri Line")

Output:

    Pehli Line

    Doosri Line

## 11. Python में Comments क्या होते हैं?

Comments ऐसी Lines होती हैं जिनका इस्तेमाल Code को समझाने के लिए किया जाता है।

Python सामान्य Single-Line Comment को Execute नहीं करता।

Comment लिखने के लिए # चिन्ह का इस्तेमाल करते हैं।

उदाहरण:

    # Yeh mera pehla Python program hai
    print("Namaste Duniya")

यहाँ # के बाद लिखा हुआ Text Comment है।

Comments से हमें और दूसरे Developers को Code समझने में आसानी होती है।

## 12. Python की सामान्य गलतियाँ (Errors)

### 1. SyntaxError क्या है?

जब हम Python का Code लिखने के नियमों का पालन नहीं करते, तो SyntaxError आ सकता है।

गलत Code:

    print("Namaste"

यहाँ आखिरी में ) नहीं लगाया गया है।

सही Code:

    print("Namaste")

### 2. NameError क्या है?

जब हम ऐसे नाम का इस्तेमाल करते हैं जिसे Python पहचान नहीं पाता, तो NameError आ सकता है।

गलत Code:

    prnt("Namaste")

यहाँ print की जगह prnt लिख दिया गया है।

सही Code:

    print("Namaste")

### 3. TypeError क्या है?

जब हम अलग-अलग प्रकार के Data पर ऐसा Operation करते हैं जो मान्य नहीं है, तो TypeError आ सकता है।

उदाहरण:

    print("Namaste" + 10)

यहाँ Text और Number को + से जोड़ने की कोशिश की गई है।

इस तरीके से String और Integer को नहीं जोड़ सकते।

## 13. आज का पूरा Practical Code

day01.py फाइल में हमने ये चीजें इस्तेमाल की हैं:

- print() Function
- Text दिखाना
- Number दिखाना
- एक साथ कई Values दिखाना
- sep Parameter
- end Parameter
- खाली Line दिखाना
- Comments लिखना

इस फाइल को चलाने के लिए:

    python3 Day-01/day01.py

## 14. Day 1 अभ्यास सूची

- [ ] Python का Version चेक किया।
- [ ] Interactive Mode खोला।
- [ ] day01.py फाइल बनाई।
- [ ] पहला Python Program चलाया।
- [ ] print() का इस्तेमाल किया।
- [ ] sep का इस्तेमाल किया।
- [ ] end का इस्तेमाल किया।
- [ ] Comments समझे।
- [ ] सामान्य Errors समझे।
- [ ] अपना काम GitHub पर Save किया।

## 15. GitHub पर Code कैसे Save करें?

इन Commands को अपने GitHub Repository के मुख्य Folder में चलाएँ:

    git status

यह बताएगा कि कौन-सी Files में बदलाव हुआ है।

    git add Day-01/

यह Day-01 Folder की Files को Git के लिए तैयार करेगा।

    git commit -m "Day 01: Python introduction and print"

यह बदलावों का एक Record बनाएगा।

    git push

यह आपके Code को GitHub पर Upload करेगा।

## 16. कल क्या सीखेंगे? (Day 2)

कल हम सीखेंगे:

- Variables क्या होते हैं?
- Assignment Operator (=) क्या होता है?
- Variable का नाम रखने के नियम क्या हैं?
- Python में Variable कैसे बनाते हैं?

आज का Day 1 पूरा हुआ।

विषय: Python का परिचय और पहला Program।
MD

echo
echo "========== DAY 1 KA PYTHON OUTPUT =========="
python3 Day-01/day01.py
echo
echo "========== GIT STATUS =========="
git status
echo
echo "Day-01 folder aur files taiyar hain."
echo
echo "GitHub par upload karne ke liye ye commands chalayein:"
echo "git add Day-01/"
echo 'git commit -m "Day 01: Python introduction and print"'
echo "git push"

