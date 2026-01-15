# Python Exercise Guide (Urdu)

## Exercise ka Maqsad (Goal)
Is exercise mein hum seekhenge ke Python mein **Matplotlib** use karke ek sadah si line plot (graph) kaise banate hain. Aur saath hi list ke aakhri item ko kaise print karte hain.

## Step-by-Step Guide (Urdu)

### 1. Aakhri Item Print Karna
Pehle humein `year` aur `pop` (population) list ke aakhri (last) numbers ko dekhna hai. Python mein list ka aakhri item access karne ke liye `-1` index use hota hai.

**Code:**
```python
print(year[-1])
print(pop[-1])
```
*Is se humein pata chale ga ke 2100 mein population kya hogi.*

### 2. Matplotlib Import Karna
Graph banane ke liye humein ek khaas library ki zaroorat hoti hai jiska naam `matplotlib` hai. Hum iska `pyplot` hissa import karte hain aur usay chota naam `plt` dete hain taake baar baar lamba naam na likhna pare.

**Code:**
```python
import matplotlib.pyplot as plt
```

### 3. Line Plot Banana
Ab hum `plt.plot()` function use karenge. Is mein pehli cheez (argument) x-axis (neeche wali line) ke liye hoti hai, jo ke `year` hai. Doosri cheez y-axis (khari line) ke liye hoti hai, jo ke `pop` hai.

**Code:**
```python
plt.plot(year, pop)
```

### 4. Plot Dikhana
Aakhir mein, graph ko screen par dikhane ke liye `plt.show()` function use kiya jata hai.

**Code:**
```python
plt.show()
```


---

## Exercise Kaise Run Karein (How to Run)

Is project mein is exercise ko run karne ke liye neeche diye gaye steps follow karein:

### Open Terminal
Apne VS Code mein Terminal open karein (Ctrl+` ya View > Terminal).

### 1. Environment Activate Karein
Sab se pehle apna "Virtual Environment" on karein taake libraries sahi se kaam karein:
```bash
source venv/bin/activate
```
*Jab ye activate ho jaye ga, to line ke shuru mein `(venv)` likha hua aayega.*

### 2. Matplotlib Install Karein
Agar aap ne pehle install nahi kiya, to ye command chalayen (sirf aik baar zaroorat hai):
```bash
pip install matplotlib
```

### 3. Script Run Karein
Ab apni file ko run karein:
```bash
python line_plot_exercise.py
```
*Run karne par console mein 2 values print hongi aur ek window mein graph khul jaye ga.*

---


## Mukammal Code (Complete Code)

Neeche diya gaya code `line_plot_exercise.py` file mein bhi मौजूद hai. Aap isay run kar ke dekh sakte hain.

```python
# 1. Print last items
print(year[-1])
print(pop[-1])

# 2. Import library
import matplotlib.pyplot as plt

# 3. Make plot
plt.plot(year, pop)

# 4. Show plot
plt.show()
```
