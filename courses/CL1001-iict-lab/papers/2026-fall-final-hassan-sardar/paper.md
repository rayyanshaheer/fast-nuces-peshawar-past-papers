# 2026-fall-final

National University of Computer and Emerging Sciences  
Peshawar Campus  

# Introduction to ICT (CL1000)  
**Final Exam Fall-26**  

Date: ____________  
Course Instructor(s)  
Mr. Hassan Sardar  
Sections: CS1A, CS1B, CS1C  

Total Time (Hrs): 2.5  
Total Marks: 100  
Total Questions: 7  



---

**Attempt all the questions.**

## General Instructions

1. Total duration is 2 Hours 30 Minutes (150 Minutes) for 100 Marks (Theory: 40, Practical: 60).  
2. Theory Answer Limit: Keep answers strictly within 2–3 lines (Q3a strictly 1 line only). Exceeding 3 lines may incur mark deductions.  
3. Calculations: Show formula, working steps, and final answer with units (1 MB = 1024 × 1024 Bytes).  
4. Aegis Starter Files, Submission & Naming (STRICT): Download the .zip archive uploaded on Aegis. Inside it are Q5.xlsx and the Q7 subfolder containing 4 files (logo.png, webpage_screenshot.png, index.html, and styles.css). Complete all practical work inside that downloaded folder and do NOT modify any provided starter data at any cost. Save MS Access as Q6.accdb in the same folder. Rename the parent folder to your Roll No., compress it to your_rollnumber.zip (or .rar), and upload. Failing to rename with your Roll No. results in a straight zero (0) — your work will NOT be checked.  
5. Zero-Tolerance Academic Integrity: Any invigilator remark for cheating, talking, or cancelled results in a straight zero (0).  

---

## PART A: THEORY [40 Marks | 60 Minutes]

**Note:** Keep descriptive answers strictly within 2–3 lines (Q3a strictly 1 line only).

### Q1: MS Office & Language Processing  
[10 marks | 15 min]

a) Why is a finalized MS Word document often converted into PDF format before sharing instead of sharing the original .docx file?  
[2]

b) Differentiate between a Transition and an Animation in MS PowerPoint.  
[2]

c) Differentiate between a Compiler and an Interpreter, giving one language example of each.  
[3]

d) Differentiate between a Syntax Error and a Semantic (Logic) Error with one short example of each.  
[3]

---

### Q2: HTML & CSS Concepts  
[10 marks | 15 min]

a) Differentiate between an ID selector (#) and a Class selector (.) in CSS. Which wins if both style the same element?  
[3]

b) Distinguish between padding and margin in the CSS Box Model.  
[2]

c) Order Inline, Internal, and External CSS from highest to lowest priority, and state which one best styles a multi-page website and why.  
[3]

d) Why must Gender radio buttons share the same name attribute, and what does colspan="3" do in an HTML table?  
[2]

---

Fall 2026  
Department of Computer Science

<!-- page 2 -->

National University of Computer and Emerging Sciences  
Peshawar Campus  

---

**Q3: Computer Graphics & Calculations**  
[10 marks | 15 min]  

a) State the difference between JPEG and JPG. (Strictly 1 line answer only.)  
[1]  

b) Why save a circular web logo as PNG instead of JPEG, and why use CMYK rather than RGB for printing?  
[3]  

c) Calculate the Megapixels (2 decimal places) and raw file size (in Bytes and MB) of a 2048 × 1024 24-bit TrueColor image (3 Bytes/pixel, 1 MB = 1024 × 1024 Bytes).  
[4]  

d) Why does a .png turn pixelated when zoomed while an .svg stays crisp, and what color is #00FF00?  
[2]  

---

**Q4: HCI & Artificial Intelligence**  
[10 marks | 15 min]  

a) Under Fitts’s Law, why place large action buttons at the bottom on mobile, and why show Skeleton Screens instead of blank screens while loading?  
[3]  

b) Differentiate between Error Prevention (good UX) and a Dark Pattern (deceptive UX), with one example each.  
[2]  

c) Why do LLMs hallucinate false facts, and what causes Bias in a Machine Learning model?  
[3]  

d) Match (i) spam email detection (labeled data) and (ii) grouping shoppers without labels to Supervised or Unsupervised Learning, justifying briefly.  
[2]  

---

**PART B: PRACTICAL APPLICATIONS [60 Marks | 90 Minutes]**  

---

**Q5: MS Excel – Student Result Sheet**  
[18 marks | 27 min]  

Open the provided Q5.xlsx file from the Aegis archive (Table 1 is in A1:E7, Table 2 is in J1:M2, and F9 holds 300). Do not change any provided data at any cost.  

**Table 1 (cells A1:E7):**  

| 101     | Ali    | 78      | 85   | 90       |
|---------|--------|---------|------|----------|
| 102     | Sara   | 65      | 72   | 80       |
| 103     | Usman  | 45      | 38   | 55       |
| 104     | Ayesha | 88      | 92   | 95       |
| 105     | Bilal  | 52      | 60   | 48       |
| 106     | Hina   | 70      | 65   | 75       |

**Table 2 (cells J1:M2 – horizontal) and helper cells (F9 = 300, J5 = 104, J6 = Math):**  

| Subject   | English     | Math       | Computer   |
|-----------|-------------|------------|------------|
| Teacher   | Mr. Ahmed   | Ms. Fatima | Mr. Hamza  |

Write the exact Excel formula for each task (write formulas only, no typed answers):  

1. Total: In cell F2, write a SUM formula to add English, Math, and Computer marks for Ali.  
[2]  

2. Average: In cell G2, write an AVERAGE formula for the three subjects of Ali.  
[2]  

3. Result: In cell H2, write an IF formula to show "Pass" if Average is 50 or above, otherwise "Fail".  
[2]  

4. MAX / MIN: In cell F10, find the highest Total in F2:F7; in F11, find the lowest Total.  
[2]  

5. COUNTIF: In cell H10, write a formula to count how many students got "Pass" in H2:H7.  
[2]  

6. Percentage (Absolute Reference): In cell I2, write a formula to divide Ali’s Total (F2) by the Max Total in F9 (300) and multiply by 100. Lock F9 so dragging down to I7 works properly.  
[3]  

7. VLOOKUP: Cell J5 contains 104. In K5, use VLOOKUP on A2:H7 to display the Name of Roll No 104.  
[3]  

Fall 2026  
Department of Computer Science

<!-- page 3 -->

National University of Computer and Emerging Sciences  
Peshawar Campus  

8. HLOOKUP: Cell J6 contains "Math". In K6, use HLOOKUP on Table 2 (J1:M2) to display the Teacher of Math. [2]  

Q5 Submission Note: Do all work directly inside Q5.xlsx without altering any given data. Every formula MUST be placed at the exact cell address asked (F2, G2, H2, F10, F11, H10, I2, K5, K6); results in other cells receive zero marks for that part.  

---  

Q6: MS Access – Library Books & Issues Database [14 marks | 21 min]  

Create a new MS Access database named Q6.accdb inside your downloaded folder containing two tables: Books (enter the 5 records below yourself) and Issues (IssueID, BookID, StudentName, IssueDate).  

| BookID | Title             | Author           | Category      | Price | Available |  
|--------|-------------------|------------------|---------------|-------|-----------|  
| 1      | Let Us C          | Yashavant Kanetkar | Programming | 950   | Yes       |  
| 2      | The Alchemist     | Paulo Coelho     | Fiction       | 700   | Yes       |  
| 3      | Clean Code        | Robert Martin    | Programming   | 2500  | Yes       |  
| 4      | Animal Farm       | George Orwell    | Fiction       | 450   | Yes       |  
| 5      | Python Crash Course | Eric Matthes    | Programming   | 2200  | No        |  

Perform the following practical tasks in MS Access:  

1. **Tables & Keys**: Create the Books and Issues tables with suitable Data Types, set BookID and IssueID as AutoNumber Primary Keys, set Issues.BookID to Number (Long Integer), and enter the 5 records into Books. [3]  

2. **Relationship**: Link Books and Issues via BookID in Relationships, and tick Enforce Referential Integrity to prevent issuing a non-existent book. [2]  

3. **Select Queries**: Create the following saved queries in Query Design View:  
   a) qryFiction: display Title and Author of all Fiction books. [2]  
   b) qryExpensive: display Title and Price of books costing more than 1000. [2]  
   c) qryAvailable: display Title and Author of books where Available is Yes. [1]  

4. **Basic Form**: Create a simple Columnar Form named frmBooks based on the Books table showing all fields. [2]  

5. **Basic Report**: Using the Report Wizard, create a simple report named rptBooksByCategory showing Title, Author, Category, and Price, grouped by Category and sorted by Title (Ascending). [2]  

Q6 Submission Note: Save your database as Q6.accdb inside your downloaded folder containing both tables (with the Books data entered), the relationship, all 3 queries, frmBooks, and rptBooksByCategory.  

---  

Fall 2026 Department of Computer Science Page 3 of 4

<!-- page 4 -->

# National University of Computer and Emerging Sciences
## Peshawar Campus

---

### Q7: HTML & CSS – Build the Web Page
[28 marks | 42 min]

Examine `webpage_screenshot.png` inside the Q7 subfolder of the Aegis archive (alongside `logo.png`, `index.html`, and `styles.css`). Build that exact webpage inside `index.html` and `styles.css`, strictly following the color palette and specifications below.

#### Color Palette (Deep Navy + Clean White + Warm Amber) & Specifications:

- **Page & Container**: `body`: Deep Navy `#102C57` bg, Verdana, `#1E293B` text, `margin: 0px`, `padding: 20px`. `.page-box`: centered `760px`, Clean White `#FFFFFF` bg, `20px` padding, `3px solid #F59E0B` border, `12px` radius.

- **Header & Nav**: Center `.site-header`. Wrap `logo.png` (`width="130"`, `alt="FAST-NUCES Logo"`) inside a new-tab link (`target="_blank"`) to `https://www.nu.edu.pk`. Add `<h1 id="main-title">` (`28px`, `#102C57`), `.badge` (`#F59E0B` bg, `#102C57` text, `6px 14px` pad, `20px` radius, `14px`), and `<nav>` links (Home, Courses, Lab Schedule, Contact Lab to `mailto:ict@nu.edu.pk`) between `<hr>` tags inside `.nav-links` (`#F8FAFC` bg, `6px` pad).

- **Course Card** (`.card-box`): `#F8FAFC` bg, `2px solid #102C57` border, `15px` pad, `8px` radius, `15px` margin; `h2`, `h3` in `#102C57`. `.course-table`: `100%` width, collapsed borders, `#FFFFFF` bg; `th` (`#102C57` bg, `#FFFFFF` text); `10px` cell pad, `1px solid #ddddd` bottom border; `tr:hover` (`#F59E0B` bg, `#FFFFFF` text). Include `<caption>`, `colspan="3"` row (`.notice-cell`), and nested `<ol> / <ul>` list.

- **Form Card** (`.card-box`): Centered `<h2>` (`.center-heading`), `<form>`, `<fieldset>`, `<legend>`, Full Name (req. text), University Email (req. email), Gender radios (Male checked, Female), Interests checkboxes (Web Design checked, Databases), Select Course `<select>` (Introduction to ICT selected, Programming Fundamentals), Remarks `<textarea>`, `.btn`: `#F59E0B` bg, `#102C57` text, and `.btn-reset`: `#102C57` bg, `#FFFFFF` text (`10px 18px` pad, no border, `6px` radius, `14px`).

- **Footer** (`.site-footer`): Centered `#102C57` bar, `#FFFFFF` text, `10px` pad, `8px` radius, `12px`, with `&copy;` text.

a) Create `index.html` (linking `styles.css`) to build the exact webpage structure above. [15]  
b) Create `styles.css` using the exact hex codes and styling rules above. [13]

---

### Q7 & Final Submission Note:
Complete code in the provided `index.html` and `styles.css` inside the Q7 subfolder alongside `logo.png` and `webpage_screenshot.png` (do not alter provided files). Rename the downloaded parent folder to your Roll No., compress as `your_rollnumber.zip` (or `.rar`), and upload. Failing to rename with your Roll No. results in a straight zero (0) — your work will NOT be checked.

---

**Best of Luck!**  
— END OF PAPER —

---

Fall 2026  
Department of Computer Science

<!-- page 5 -->

National University of Computer and Emerging Sciences  
Peshawar Campus  

# ICT Lab (CL1000)  
**Final Exam Fall-26**  

Date: ________  
Course Instructor(s)  
Mr. Aais Rabbani  

Total Time (Hrs): 3:00  
Total Marks: 100  
Total Questions: 11  


---

**Do not write below this line**

**Attempt all the questions.**

- Part A is theory (40 marks) and must be answered on the answer sheet. Part B is practical (60 marks) and must be done on the computer.  
- The suggested time for each question is given next to its marks.  
- Save all practical files in a folder named with your roll number, for example `p26xxxxx_CS_A`, and name each file as asked in its question.  
- Make sure you upload the correct files on Aegis. Uploading the right file is your own responsibility.  
- Calculators, mobile phones and the Internet are not allowed. Only the internal network may be used, to get the given files and to upload your work on Aegis.  

---

## Part A: Theory  
[40 marks]

**Q1: What is the difference between an IP address and a MAC address?**  
[4 marks, 8 min]

**Q2: What is DNS (Domain Name System)? Briefly explain how it works when you type a website address such as www.nu.edu.pk in your browser.**  
[4 marks, 8 min]

**Q3: What is the difference between supervised learning and unsupervised learning?**  
[4 marks, 8 min]

**Q4: What is the difference between a static website and a dynamic website?**  
[4 marks, 8 min]

**Q5: Why is plain natural human language (such as English or Urdu) not used for programming a computer?**  
[4 marks, 8 min]

**Q6: A compiler converts the code you write into machine code in a series of phases. Draw a labelled diagram showing all the phases of a compiler in the correct order, starting from your source code and ending with machine code. Write one line about what each phase does.**  
[6 marks, 15 min]

**Q7: Write a regular expression (regex) for each of the following.**  
[6 marks, 10 min]  

a. A Pakistani CNIC number, for example 17301-1234567-1. [2]  

b. A FAST roll number, for example [REDACTED]. [2]  

c. A Pakistani mobile number, for example 0300-1234567 or 03001234567 (the dash is optional). [2]  

---

Fall 2026  
Department of Computer Science

<!-- page 6 -->

National University of Computer and Emerging Sciences  
Peshawar Campus  

Q8: In the first phase of a compiler (Lexical Analysis), your code is broken into tokens. The rules for counting tokens are given below. [8 marks, 15 min]  

A token is one "word" of code. Keywords (int, if, while), names (x, total), numbers (10), operators (+, =) and punctuation ( (, ), {, }, ; ) are each counted as one token. A new line is also counted as one token, so the end of every line, including the last line, counts as one token. Spaces and comments are not counted. Two-character operators such as >=, <=, ==, !=, ++, += and << are counted as one token, and a string in quotes, such as "Hello World", is also one token.  

Using these rules, count the total number of tokens in the code below. Show your working line by line (number of tokens in each line), then write the total.  

```text
1 int total = 0;        // start
2 while (total <= 10)
3 {
4     total += 2;
5 }
6 printf("Total is done");
```

Part B: Practical [60 marks]  

Q9: [20 marks, 30 min]  

Using HTML only (no CSS), make the web page shown below. Save it as Q9_Registration.html. Your page must look like the picture.  

  

Requirements:  

1. Structure and text: use <!DOCTYPE html>, <html>, <head> and <body>; the browser tab title must be Society Registration. Add the main heading, the paragraph and the three sub-headings as shown. [2]  

2. Lists: Our Societies is an ordered (numbered) list and Why Join? is an unordered (bulleted) list. [3]  

3. Nested lists: under each society in the numbered list, add a bulleted list of its two events, inside that society's list item, exactly as shown. [4]  

4. Form and input fields: put all the fields inside a <form>. Full Name and Roll No are text boxes, Email is an email box and Password is a password box. Show the grey hint text (placeholder): Enter your name, 26p-xxxx and you@example.com. [3]  

5. Radio buttons: Male and Female; only one can be selected at a time. [2]  

6. Drop-down list: Society, with the three options Computing Society, Sports Society and Literary Society. [2]  

7. Checkboxes: Coding, Sports, Debating and Gaming; more than one can be selected. [2]  

8. Buttons: two buttons, Submit and Reset, at the end of the form. [2]  

Fall 2026  
Department of Computer Science

<!-- page 7 -->

National University of Computer and Emerging Sciences  
Peshawar Campus  

Q10:                                                                 [20 marks, 40 min]  

Using HTML and CSS, make the web page shown below and save it as Q10_Places.html. Write the CSS inside a `<style>` tag or in a separate CSS file. Use the three pictures swat.png, lahore.png and karachi.png given to you on Aegis. Use flexbox for all the alignment (do not use tables, float or text-align). The picture is printed in black and white; use the colours written in the steps.  


![Diagram showing "Visit Pakistan" heading with three boxes: Swat (Valleys and mountains), Lahore (Forts and food), Karachi (City by the sea)](assets/fig_p07_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph TD
    A[Visit Pakistan] --> B[Swat]
    A --> C[Lahore]
    A --> D[Karachi]
    
    B --> E[Valleys and mountains]
    C --> F[Forts and food]
    D --> G[City by the sea]
```

- The diagram consists of a main heading "Visit Pakistan" connected to three distinct regions: Swat, Lahore, and Karachi.
- Each region has an associated descriptive label: Swat → "Valleys and mountains", Lahore → "Forts and food", Karachi → "City by the sea".
- The boxes for Swat, Lahore, and Karachi are visually distinct by border style (solid, dashed, dotted respectively), but this is not represented in the Mermaid diagram as Mermaid does not support border styles.

</details>
  

**HTML structure:**  
div.title  
h1  
div.container  
  div.box.swat → h2, img, p  
  div.box.lahore → h2, img, p  
  div.box.karachi → h2, img, p  

**What to do:**  

1. **Page**: the whole page has a lightyellow background and the font Arial. [2]  

2. **Heading**: put the heading *Visit Pakistan* (`<h1>`) inside a div with class `title`, in red colour. Make this div a flexbox and use `justify-content` to put the heading in the centre. [3]  

3. **Boxes**: make three divs, one for each city. Each div has two classes: `box` and the city’s own class (`swat`, `lahore` or `karachi`). Inside each one, put the city name (`<h2>`), its picture and one line about the city (`<p>`), in this order. [3]  

4. **Side by side**: put the three boxes inside a div with class `container`. Make it a flexbox with `justify-content: space-around` so the boxes are side by side with space around them. [3]  

5. **Inside each box**: make the `.box` class a flexbox too. Use `flex-direction: column` so the name, picture and line are one below the other, and `align-items: center` to put them in the centre. Give every box rounded corners of 10px. [4]  

6. **Colours and borders of the boxes**:  
   - Swat: lightgreen background, darkgreen text, 3px solid green border;  
   - Lahore: red background, yellow text, 3px dashed darkred border;  
   - Karachi: lightblue background, navy text, 3px dotted blue border. [3]  

7. **Pictures**: every picture is 150px wide with a 2px solid orange border. [2]  

Fall 2026  
Department of Computer Science

<!-- page 8 -->

National University of Computer and Emerging Sciences  
Peshawar Campus  

Q11:                                                                 [20 marks, 30 min]  

Open the file Q11_Cricket.xlsx given to you on Aegis. The table below is already entered in it; do not retype them. Use formulas only (no typed answers) and save your work in the same file.  

Table (cells A1:F9) – runs scored by each player in a 4-match series:  

|       | A       | B        | C       | D       | E       | F       |  
|-------|---------|----------|---------|---------|---------|---------|  
| 1     | Player  | Team     | Match 1 | Match 2 | Match 3 | Match 4 |  
| 2     | Ali     | Peshawar | 45      | 60      | 12      | 50      |  
| 3     | Hamza   | Lahore   | 30      | 25      | 80      | 10      |  
| 4     | Usman   | Karachi  | 70      | 40      | 55      | 35      |  
| 5     | Bilal   | Quetta   | 5       | 15      | 20      | 8       |  
| 6     | Saad    | Islamabad| 60      | 75      | 30      | 45      |  
| 7     | Fahad   | Multan   | 22      | 18      | 40      | 33      |  
| 8     | Zain    | Peshawar | 90      | 10      | 65      | 20      |  
| 9     | Haris   | Lahore   | 12      | 50      | 25      | 60      |  

Note: first write the column headings **Total**, **Average**, **Highest**, **Lowest** and **Status** in cells G1 to K1.  

What to do:  

1. **SUM**: in column G (Total), find the total runs of each player. [2]  
2. **AVERAGE**: in column H (Average), find the average runs of each player. [2]  
3. **MAX / MIN**: in column I (Highest) find each player's highest score, and in column J (Lowest) his lowest score. [2]  
4. **IF**: in column K (Status), show **Star Player** if the Total is 150 or more, otherwise show **Keep Trying**. [2]  
5. **Highest and lowest Total**: in cell G11 use **MAX** to find the highest value in the Total column (G2:G9), and in cell G12 use **MIN** to find the lowest value in the Total column (G2:G9). [2]  
6. **VLOOKUP**: type **Usman** in cell M2. In cell N2 use **VLOOKUP** to show his Team from the table. [2]  
7. **Formatting**: make the heading row (A1:K1) **bold** and apply **All Borders** to the whole table (A1:K9). [2]  
8. **Chart**: insert a **Clustered Column** chart showing each Player's Total (A1:A9 and G1:G9). Give it the title **Total Runs in the Series** and show the **data labels** (the number on top of each bar). Hint: select A1:A9, then hold Ctrl and select G1:G9. [4]  
9. **Pie chart**: insert a **Pie chart** showing Saad’s runs in the 4 matches (C1:F1 and C6:F6). Give it the title **Saad’s Runs per Match** and show the **percentages** on the slices. Hint: use Ctrl as in step 8. [2]  

— Good Luck —
