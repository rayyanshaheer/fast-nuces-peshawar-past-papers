# 2024-spring-final

National University of Computer and Emerging Sciences  
Peshawar Campus  

---

**CLO # 2: Implement software design patterns as a part of software construction activity**  

**Q2: Question statement ............**  
[10 marks]

You are hired to build a web-based interactive learning tool for a course page. The application starts as a static page containing course content and evolves into a full-featured AI-powered assistant that lets students ask questions about the page content.

Below are the client's evolving requirements over time:

| Requirement 1 | Display static course reading material. |
|---------------|-----------------------------------------|
| Requirement 2 | Add an interactive UI with a input text box and a response box where the user can test entering prompts (UI mocking without live AI integration). |
| Requirement 3 | Connect the UI to a live LLM API endpoint (e.g., Groq/OpenAI) using asynchronous JavaScript fetch() so that user prompts return real AI responses directly in the browser. |
| Requirement 4 | Enhance the system so the AI dynamically reads the text content from the HTML body, acting as a context-aware assistant strictly answering questions based on current page context. |

---

Based on above scenario, answer the following questions precisely.

i. Why is an incremental development model better suited for this project compared to a traditional Waterfall model? Highlight two advantages based on the project requirements.

ii. Assume that you have decided to deliver the above product into three different increments (version 1, version 2 and version 3). Trace the progression from version 1 to version 3. Outline the key feature/capability added at each increment, also specify the tools/technologies/frameworks/libraries to be used at each version.

iii. Let’s focus on final increment i.e. version 3, to achieve context-awareness in v3, client-side DOM extraction (document.body.innerText) was selected. Identify one limitation or risk of using document.body.innerText directly to extract context for LLM prompts (consider large pages, non-relevant UI text, or performance).

---

Spring 2024  
Department of Computer Science
