from django.core.management.base import BaseCommand
from game.models import Level

class Command(BaseCommand):
    help = 'Seed levels for beginner, moderate and advanced topics for Python and Java with storytelling content'

    def handle(self, *args, **options):
        # Rich storytelling content for each topic. Where appropriate, both python and java snippets are provided.
        beginner = [
            {
                "title": "Variables & Data Types",
                "story_py": (
                    "Alex wanted to keep score while playing a tiny game. \n"
                    "They wrote `score = 5` and noticed the number changes when they add points. \n"
                    "Soon they learned that some values are numbers (int, float) and some are text (str), and each type tells the computer how to use the value."
                ),
                "syntax_py": "score = 5  # int\nname = 'Ada'  # str",
                "example_py": "score = int(input('Score: '))\nprint('Score is', score)",
                "story_java": (
                    "Maya recorded her points using an integer variable. \n"
                    "She wrote `int score = 5;` and later printed it. \n"
                    "Java has types like int, double and String to tell the program how to store values."
                ),
                "syntax_java": "int score = 5;\nString name = \"Ada\";",
                "example_java": "Scanner s = new Scanner(System.in);\nint score = Integer.parseInt(s.nextLine());\nSystem.out.println(score);",
                "hint": "Remember: strings store text, numbers store numeric values.",
                "quiz": "What type would you use to store 3.14?",
                "correct_answer": "float",
            },
            {
                "title": "Input & Output",
                "story_py": (
                    "On a rainy day, Jordan wanted the computer to greet visitors by name. \n"
                    "They used `name = input()` to ask for a name and `print()` to say hello — simple and friendly."
                ),
                "syntax_py": "name = input('Name: ')\nprint('Hello', name)",
                "example_py": "Enter name 'Ada' -> output 'Hello Ada'",
                "story_java": (
                    "Rina built a tiny program that asks for a name. \n"
                    "Using a Scanner, she read the visitor's name and printed a welcome message."
                ),
                "syntax_java": "Scanner s = new Scanner(System.in);\nString name = s.nextLine();\nSystem.out.println(\"Hello \" + name);",
                "example_java": "Input 'Ada' -> prints 'Hello Ada'",
                "hint": "Input usually returns text; convert when you need numbers.",
                "quiz": "Which function reads a line from the user in Python?",
                "correct_answer": "input",
            },
            {
                "title": "Operators",
                "story_py": (
                    "Sam used operators to count coins: `+` adds, `-` subtracts, and `%` finds remainders. \n"
                    "Operators help the program do math and checks like 'is this bigger?'."
                ),
                "syntax_py": "3 + 2 == 5  # True\n4 * 2  # 8",
                "example_py": "print(4 % 2)  # 0",
                "story_java": (
                    "In Java, Lina uses `+` and `-` for math and `==` for comparing primitive values like ints."
                ),
                "syntax_java": "int a = 3 + 2;\nboolean eq = (a == 5);",
                "example_java": "System.out.println(4 % 2);  // 0",
                "hint": "== checks equality for primitive values in Java, and in Python it checks equality too.",
                "quiz": "Which operator checks equality?",
                "correct_answer": "==",
            },
            {
                "title": "Conditional Statements",
                "story_py": (
                    "When the lights went out, Priya's program had to decide whether to switch on a lamp. \n"
                    "Using `if`, it checked the condition and acted accordingly — simple decisions made by code."
                ),
                "syntax_py": "if x > 0:\n    print('positive')\nelse:\n    print('non-positive')",
                "example_py": "Check if a number is even or odd.",
                "story_java": (
                    "Java uses `if (x > 0) { ... } else { ... }` to choose branches — the idea is the same, with braces and parentheses."
                ),
                "syntax_java": "if (x > 0) {\n    System.out.println(\"positive\");\n} else {\n    System.out.println(\"non-positive\");\n}",
                "hint": "Think of `if` as asking a yes/no question and running code when it's yes.",
                "quiz": "Which keyword checks an additional condition in Python?",
                "correct_answer": "elif",
            },
            {
                "title": "Loops",
                "story_py": (
                    "Mika wanted to print each name in a list. \n"
                    "They used a `for` loop to step through items and a `while` loop to repeat until a condition changed."
                ),
                "syntax_py": "for i in range(3):\n    print(i)\nwhile x < 5:\n    x += 1",
                "example_py": "Print numbers 0..2 with a for loop.",
                "story_java": (
                    "In Java, a `for (int i=0; i<3; i++)` loop achieves the same result — loops are tools to repeat actions."
                ),
                "syntax_java": "for (int i = 0; i < 3; i++) {\n    System.out.println(i);\n}",
                "hint": "Use for when you know how many times to repeat; while when the condition controls repetition.",
                "quiz": "Which loop runs while a condition is true?",
                "correct_answer": "while",
            },
            {
                "title": "break, continue, pass",
                "story_py": (
                    "During a treasure hunt, Rafi skipped the broken chests with `continue`, stopped when the map was found with `break`, and left a `pass` as a placeholder to come back later."
                ),
                "syntax_py": "for i in range(5):\n    if i == 3: break",
                "example_py": "Skip even numbers with continue.",
                "story_java": (
                    "Java has `break` and `continue` with similar behavior in loops; there is no `pass` keyword, but empty blocks act similarly."
                ),
                "syntax_java": "for (int i=0;i<5;i++) {\n    if (i==3) break;\n}",
                "hint": "`break` stops the loop; `continue` moves to the next item.",
                "quiz": "Which statement stops the loop immediately?",
                "correct_answer": "break",
            },
            {
                "title": "Strings & String Methods",
                "story_py": (
                    "A note from Sam said 'Hello'. Sam used string methods to change it to 'HELLO' and split words when needed — strings are flexible and full of helpers."
                ),
                "syntax_py": "s = 'hello'\nprint(s.upper())  # 'HELLO'",
                "example_py": "s.split() -> ['hello']",
                "story_java": (
                    "Java's `String` class offers methods like `.toUpperCase()` and `.split()` to work with text."
                ),
                "syntax_java": "String s = \"hello\";\nSystem.out.println(s.toUpperCase());",
                "hint": "Strings often have helpful methods you can call directly.",
                "quiz": "Which method makes text uppercase in Python?",
                "correct_answer": "upper",
            },
            {
                "title": "Lists & List Methods",
                "story_py": (
                    "Lina kept a list of favorite books and used `append()` when she found a new one. Lists are ordered collections that grow and shrink."
                ),
                "syntax_py": "lst = [1,2,3]\nlst.append(4)",
                "example_py": "len([1,2]) -> 2",
                "story_java": (
                    "In Java, an `ArrayList` provides similar behavior with `add()` and `size()` methods."
                ),
                "syntax_java": "ArrayList<Integer> lst = new ArrayList<>();\nlst.add(4);",
                "hint": "Lists are mutable — you can change them.",
                "quiz": "Which method adds an item to the end of a Python list?",
                "correct_answer": "append",
            },
            {
                "title": "Tuples",
                "story_py": (
                    "Tuples are like lists that never change — Maya used them to store fixed configuration options and felt safe knowing they couldn't be altered."
                ),
                "syntax_py": "t = (1, 'a')",
                "example_py": "t[0] -> 1",
                "story_java": (
                    "Java doesn't have tuples built-in the same way, but immutable pairs can be simulated with small classes or records."
                ),
                "syntax_java": "// Use a small class or record for fixed pairs",
                "hint": "Tuples are immutable — once created, they stay the same.",
                "quiz": "Are tuples mutable or immutable?",
                "correct_answer": "immutable",
            },
            {
                "title": "Sets",
                "story_py": (
                    "Sets are like a bag where duplicates vanish — Omar used a set to keep unique friend names."
                ),
                "syntax_py": "s = {1,2,3}\ns.add(4)",
                "example_py": "{1,2,2} -> {1,2}",
                "story_java": (
                    "Java's HashSet gives the same uniqueness guarantee and fast membership checks."
                ),
                "syntax_java": "HashSet<Integer> s = new HashSet<>();\ns.add(4);",
                "hint": "Sets remove duplicates automatically.",
                "quiz": "What property do sets enforce on elements?",
                "correct_answer": "uniqueness",
            },
            {
                "title": "Dictionaries",
                "story_py": (
                    "Dakota mapped names to phone numbers using a dictionary — keys point to values so you can find things quickly."
                ),
                "syntax_py": "d = {'a': 1}\nprint(d['a'])",
                "example_py": "{'x':10}['x'] -> 10",
                "story_java": (
                    "Java's Map interface (like HashMap) stores key:value pairs for quick lookup."
                ),
                "syntax_java": "HashMap<String,Integer> d = new HashMap<>();\nd.put(\"x\", 10);\nSystem.out.println(d.get(\"x\"));",
                "hint": "Dictionaries/maps use keys to find values quickly.",
                "quiz": "What data structure uses key:value pairs?",
                "correct_answer": "dictionary",
            },
            {
                "title": "Type Casting",
                "story_py": (
                    "When Ava read a number from input, it came as text. She cast it to an int to do math — conversion is the bridge between text and numbers."
                ),
                "syntax_py": "int('3') -> 3",
                "example_py": "float('3.5') -> 3.5",
                "story_java": (
                    "In Java, use Integer.parseInt() or Double.parseDouble() to convert text to numbers."
                ),
                "syntax_java": "int x = Integer.parseInt(\"3\");",
                "hint": "Conversion functions can fail if the format is wrong.",
                "quiz": "Which function converts to integer in Python?",
                "correct_answer": "int",
            },
            {
                "title": "Basic Functions",
                "story_py": (
                    "To avoid repeating code, Noor put a small calculation into a function called `add`. \n"
                    "Now she calls `add(2,3)` whenever she needs that sum — functions keep code tidy."
                ),
                "syntax_py": "def add(a,b):\n    return a+b",
                "example_py": "add(2,3) -> 5",
                "story_java": (
                    "Java uses methods inside classes; a small static method can play the same role as a function."
                ),
                "syntax_java": "static int add(int a, int b) { return a+b; }",
                "hint": "Use return to send back results from a function.",
                "quiz": "Which keyword defines a function in Python?",
                "correct_answer": "def",
            },
            {
                "title": "Scope of Variables",
                "story_py": (
                    "Riley found a bug caused by a variable defined inside a function — it wasn't visible outside. \n"
                    "Learning local vs global scope helped avoid accidental mistakes."
                ),
                "syntax_py": "x = 1\ndef f():\n    y = 2",
                "example_py": "y is not visible outside f().",
                "story_java": (
                    "Java's local variables exist inside methods; fields on objects act like broader-scoped variables."
                ),
                "syntax_java": "int x = 1;\nvoid f() { int y = 2; }",
                "hint": "Be cautious when modifying globals from inside functions.",
                "quiz": "Where is a variable defined inside a function accessible?",
                "correct_answer": "locally",
            },
            {
                "title": "Basic File Handling",
                "story_py": (
                    "To save notes, Leo opened a file for writing with `open` and used `with` so the file closed automatically. \n"
                    "Reading and writing lets your program keep information between runs."
                ),
                "syntax_py": "with open('file.txt','w') as f:\n    f.write('hi')",
                "example_py": "Read text with f.read()",
                "story_java": (
                    "Java uses FileReader/FileWriter or newer APIs like Files.readAllLines to work with files."
                ),
                "syntax_java": "Files.writeString(Path.of(\"file.txt\"), \"hi\");",
                "hint": "Use `with` in Python to automatically close files.",
                "quiz": "Which mode opens a file for writing in Python?",
                "correct_answer": "w",
            },
            {
                "title": "Error Types",
                "story_py": (
                    "One afternoon, a missing colon caused a SyntaxError — the interpreter couldn't understand the code. \n"
                    "Runtime errors happen while running, and logical errors mean the program runs but does the wrong thing."
                ),
                "syntax_py": "print('missing parenthesis'  # SyntaxError)",
                "example_py": "Divide by zero -> RuntimeError",
                "story_java": (
                    "Java reports compilation errors for syntax problems and throws exceptions for runtime issues."
                ),
                "syntax_java": "// Missing semicolon -> compile error",
                "hint": "Read tracebacks to find where errors occur.",
                "quiz": "Which error happens when code cannot be parsed?",
                "correct_answer": "SyntaxError",
            },
        ]

        moderate = [
            {
                "title": "Advanced Functions",
                "story_py": (
                    "Mira wrote a flexible function that accepts extra values using `*args` and named options with `**kwargs`. \n"
                    "This let her build utilities that work in many situations without rewriting them."
                ),
                "syntax_py": "def f(a, b=2, *args, **kwargs): pass",
                "example_py": "f(1, x=3)",
                "story_java": (
                    "In Java, method overloading and varargs serve similar roles; varargs let you accept many arguments."
                ),
                "syntax_java": "static void f(int a, int... others) { }",
                "hint": "*args collects extra positional args; **kwargs collects named ones.",
                "quiz": "Which symbol starts keyword arguments dictionary in Python?",
                "correct_answer": "**",
            },
            {
                "title": "Lambda Functions",
                "story_py": (
                    "For a quick transform, Ben used a lambda to square numbers in a single line — short and expressive."
                ),
                "syntax_py": "square = lambda x: x*x",
                "example_py": "square(3) -> 9",
                "story_java": (
                    "Java uses small anonymous functions via lambdas too (since Java 8), commonly with streams."
                ),
                "syntax_java": "Function<Integer,Integer> square = x -> x*x;",
                "hint": "Lambdas are best for simple, short functions.",
                "quiz": "What keyword creates an anonymous function in Python?",
                "correct_answer": "lambda",
            },
            {
                "title": "Recursion",
                "story_py": (
                    "To find the number of steps, Noor used recursion — the function calls itself with a smaller problem until a base case stops it."
                ),
                "syntax_py": "def fact(n):\n    if n<=1: return 1\n    return n*fact(n-1)",
                "example_py": "fact(3) -> 6",
                "story_java": (
                    "Recursion in Java looks similar; ensure each call moves toward the base case to avoid infinite loops."
                ),
                "syntax_java": "static int fact(int n) { if (n<=1) return 1; return n*fact(n-1); }",
                "hint": "Always include a base case so recursion can stop.",
                "quiz": "What must a recursive function have to stop?",
                "correct_answer": "base case",
            },
            {
                "title": "Comprehensions",
                "story_py": (
                    "Ava transformed a list of numbers into doubled values in one compact line using a list comprehension — neat and fast to write."
                ),
                "syntax_py": "[x*2 for x in range(5)]",
                "example_py": "[0,2,4,6,8]",
                "story_java": (
                    "Java uses streams and map() to achieve similar concise transformations."
                ),
                "syntax_java": "IntStream.range(0,5).map(x->x*2).boxed().collect(Collectors.toList());",
                "hint": "Comprehensions are concise alternatives to loops for building lists.",
                "quiz": "Which syntax creates a list comprehension in Python?",
                "correct_answer": "[expr for ...]",
            },
            {
                "title": "Exception Handling",
                "story_py": (
                    "When a user typed text instead of a number, the program caught the ValueError and asked for a correct input — graceful recovery keeps the program friendly."
                ),
                "syntax_py": "try:\n    int('a')\nexcept ValueError:\n    print('not a number')",
                "example_py": "Catch and handle ValueError.",
                "story_java": (
                    "Java uses try/catch/finally to handle exceptions; handling just the expected errors keeps programs clear."
                ),
                "syntax_java": "try { Integer.parseInt(s); } catch (NumberFormatException e) { System.out.println(\"not a number\"); }",
                "hint": "Catch specific exceptions rather than using a bare except.",
                "quiz": "Which block always runs after try in Python?",
                "correct_answer": "finally",
            },
            {
                "title": "Modules & Packages",
                "story_py": (
                    "Jules split helpers into a module and imported them elsewhere — organizing code makes projects easier to manage."
                ),
                "syntax_py": "import math\nmath.sqrt(4)",
                "example_py": "Use pip to install packages.",
                "story_java": (
                    "Java organizes code with packages and imports; keeping related classes together helps navigation."
                ),
                "syntax_java": "import java.util.*;",
                "hint": "Use modules to keep code reusable and tidy.",
                "quiz": "What statement imports code from a module in Python?",
                "correct_answer": "import",
            },
            {
                "title": "Virtual Environments",
                "story_py": (
                    "Sami used a virtual environment so their project could use a specific library version without affecting other projects. \n"
                    "This keeps setups isolated and predictable."
                ),
                "syntax_py": "python -m venv venv\nvenv\\Scripts\\activate",
                "example_py": "pip install requests",
                "story_java": (
                    "Java uses build tools like Maven or Gradle to manage project dependencies similarly."
                ),
                "syntax_java": "// Use Maven/Gradle to manage dependencies",
                "hint": "Activate your virtual environment before installing packages.",
                "quiz": "Which tool creates a virtual environment in Python?",
                "correct_answer": "venv",
            },
            {
                "title": "File Handling (CSV, JSON)",
                "story_py": (
                    "Mina saved scores to a JSON file and later loaded them to resume the game — JSON and CSV help store structured data between runs."
                ),
                "syntax_py": "import json\njson.loads('{\"a\":1}')",
                "example_py": "json.loads('{\"a\":1}') -> {'a':1}",
                "story_java": (
                    "Java can use libraries to read/write JSON and CSV files for data interchange."
                ),
                "syntax_java": "// Use Jackson or Gson to parse JSON in Java",
                "hint": "JSON stores structured data like dictionaries and lists.",
                "quiz": "Which module loads JSON strings in Python?",
                "correct_answer": "json",
            },
            {
                "title": "Regular Expressions",
                "story_py": (
                    "When searching logs, Noor used a regular expression to find phone numbers quickly — patterns can match text based on rules."
                ),
                "syntax_py": "import re\nre.search(r'\d+', 'abc123')",
                "example_py": "Find digits inside text.",
                "story_java": (
                    "Java's regex support via java.util.regex helps detect patterns in large text data."
                ),
                "syntax_java": "Pattern p = Pattern.compile(\"\\d+\"); Matcher m = p.matcher(\"abc123\");",
                "hint": "Test your regular expressions on sample text first.",
                "quiz": "Which module provides regex support in Python?",
                "correct_answer": "re",
            },
        ]

        moderate = [
            {
                "title": "Advanced Functions",
                "story_py": (
                    "Mira wrote a flexible function that accepts extra values using `*args` and named options with `**kwargs`. \n"
                    "This let her build utilities that work in many situations without rewriting them."
                ),
                "syntax_py": "def f(a, b=2, *args, **kwargs): pass",
                "example_py": "f(1, x=3)",
                "story_java": (
                    "In Java, method overloading and varargs serve similar roles; varargs let you accept many arguments." 
                ),
                "syntax_java": "static void f(int a, int... others) { }",
                "hint": "*args collects extra positional args; **kwargs collects named ones.",
                "quiz": "Which symbol starts keyword arguments dictionary in Python?",
                "correct_answer": "**",
            },
            {
                "title": "Lambda Functions",
                "story_py": "For a short one-line function, Lina used lambda to make small transformations quickly.",
                "syntax_py": "square = lambda x: x*x",
                "example_py": "square(3) -> 9",
                "story_java": "Java uses lambda expressions with streams for concise operations.",
                "syntax_java": "Function<Integer,Integer> square = x -> x*x;",
                "hint": "Lambdas are best for simple, short functions.",
                "quiz": "What keyword creates an anonymous function in Python?",
                "correct_answer": "lambda",
            },
            {
                "title": "Recursion",
                "story_py": "Noor used recursion to break a problem into smaller copies of itself, always ensuring a base case to stop.",
                "syntax_py": "def fact(n):\n    if n<=1: return 1\n    return n*fact(n-1)",
                "example_py": "fact(3) -> 6",
                "story_java": "Recursion works in Java similarly; watch stack depth for very deep recursion.",
                "syntax_java": "static int fact(int n) { if (n<=1) return 1; return n*fact(n-1); }",
                "hint": "Always include a base case so recursion can stop.",
                "quiz": "What must a recursive function have to stop?",
                "correct_answer": "base case",
            },
            {
                "title": "Comprehensions",
                "story_py": "Ava transformed a list in one line with a comprehension — compact and expressive.",
                "syntax_py": "[x*2 for x in range(5)]",
                "example_py": "[0,2,4,6,8]",
                "story_java": "Java streams provide a functional way to transform collections concisely.",
                "syntax_java": "IntStream.range(0,5).map(x->x*2).boxed().collect(Collectors.toList());",
                "hint": "Comprehensions are concise alternatives to loops for building lists.",
                "quiz": "Which syntax creates a list comprehension in Python?",
                "correct_answer": "[expr for ...]",
            },
            {
                "title": "Exception Handling",
                "story_py": "When a conversion failed, the program caught the error and asked for valid input — graceful handling keeps users happy.",
                "syntax_py": "try:\n    int('a')\nexcept ValueError:\n    print('not a number')",
                "example_py": "Catch and handle ValueError.",
                "story_java": "Java uses try/catch to handle exceptions and finally blocks for cleanup.",
                "syntax_java": "try { Integer.parseInt(s); } catch (NumberFormatException e) { System.out.println(\"not a number\"); }",
                "hint": "Catch specific exceptions rather than using a bare except.",
                "quiz": "Which block always runs after try in Python?",
                "correct_answer": "finally",
            },
            {
                "title": "Modules & Packages",
                "story_py": "Jules split helpers into a module and imported them elsewhere; organization scales projects smoothly.",
                "syntax_py": "import math\nmath.sqrt(4)",
                "example_py": "Use pip to install packages.",
                "story_java": "Packages keep Java classes organized and easy to import.",
                "syntax_java": "import java.util.*;",
                "hint": "Use modules to keep code reusable and tidy.",
                "quiz": "What statement imports code from a module in Python?",
                "correct_answer": "import",
            },
            {
                "title": "Virtual Environments",
                "story_py": "Sami used a virtual environment to keep dependencies local and avoid version clashes.",
                "syntax_py": "python -m venv venv\nvenv\\Scripts\\activate",
                "example_py": "pip install requests",
                "story_java": "Maven or Gradle manages Java project dependencies similarly.",
                "syntax_java": "// Use Maven/Gradle to manage dependencies",
                "hint": "Activate your virtual environment before installing packages.",
                "quiz": "Which tool creates a virtual environment in Python?",
                "correct_answer": "venv",
            },
            {
                "title": "File Handling (CSV, JSON)",
                "story_py": "Mina saved scores to JSON and loaded them later — JSON stores structured data simply.",
                "syntax_py": "import json\njson.loads('{\"a\":1}')",
                "example_py": "json.loads('{\"a\":1}') -> {'a':1}",
                "story_java": "Java has libraries like Jackson to parse JSON easily.",
                "syntax_java": "// Use Jackson or Gson to parse JSON in Java",
                "hint": "JSON stores structured data like dictionaries and lists.",
                "quiz": "Which module loads JSON strings in Python?",
                "correct_answer": "json",
            },
            {
                "title": "Regular Expressions",
                "story_py": "Noor used regex to find phone numbers in logs — patterns let you search text cleverly.",
                "syntax_py": "import re\nre.search(r'\d+', 'abc123')",
                "example_py": "Find digits inside text.",
                "story_java": "Java supports regex with java.util.regex for powerful text searches.",
                "syntax_java": "Pattern p = Pattern.compile(\"\\d+\"); Matcher m = p.matcher(\"abc123\");",
                "hint": "Test your regular expressions on sample text first.",
                "quiz": "Which module provides regex support in Python?",
                "correct_answer": "re",
            },
        ]


        # XP map: beginner=10, moderate=20, advanced=30
        xp_map = {"beginner": 10, "moderate": 20, "advanced": 30}

        # Helper to create or update a level
        def upsert_level(number, lang, title, story, syntax, example, hint, quiz, correct_answer, difficulty, xp):
            Level.objects.update_or_create(
                number=number,
                language=lang,
                defaults={
                    'title': title,
                    'story': story,
                    'syntax': syntax,
                    'example': example,
                    'hint': hint,
                    'quiz': quiz,
                    'correct_answer': correct_answer,
                    'difficulty': difficulty,
                    'xp_reward': xp,
                }
            )

        # Build full topic lists with both language-specific fields
        # (Reconstruct moderate and advanced topics with the same structures as beginner, but using the existing lists above.)
        # For brevity and safety, reuse the earlier definitions but ensure language-specific fields are present.

        # Flattened topic lists for seeding (we'll expand into lesson/practice/quiz blocks)
        b_topics = beginner

        # Moderate and advanced were defined earlier; for safety, define simple copies using existing moderate/advanced content
        # We'll manually create a smaller set for moderate/advanced based on earlier definitions
        moderate_topics = [
            {
                'title': 'Advanced Functions',
                'story_py': 'Mira built flexible functions using default args and *args/**kwargs to keep code reusable.',
                'syntax_py': 'def f(a, b=2, *args, **kwargs): pass',
                'example_py': 'f(1, x=3)',
                'story_java': 'Method overloading and varargs in Java provide similar flexibility.',
                'syntax_java': 'static void f(int a, int... others) { }',
                'hint': '*args collects extra positional args; **kwargs collects named ones.',
                'quiz': 'Which symbol starts keyword arguments dictionary in Python?',
                'correct_answer': '**',
            },
            {
                'title': 'Lambda Functions',
                'story_py': 'For short one-line transformations, lambdas are handy and concise.',
                'syntax_py': 'square = lambda x: x*x',
                'example_py': 'square(3) -> 9',
                'story_java': 'Java lambdas offer concise function literals used with streams.',
                'syntax_java': 'Function<Integer,Integer> square = x -> x*x;',
                'hint': 'Lambdas are best for small, single-expression logic.',
                'quiz': 'What keyword creates an anonymous function in Python?',
                'correct_answer': 'lambda',
            },
            {
                'title': 'Recursion',
                'story_py': 'Recursion solves a problem by solving smaller copies of itself until a base case stops it.',
                'syntax_py': 'def fact(n):\n    if n<=1: return 1\n    return n*fact(n-1)',
                'example_py': 'fact(3) -> 6',
                'story_java': 'Recursion in Java works the same way; ensure a correct base case.',
                'syntax_java': 'static int fact(int n) { if (n<=1) return 1; return n*fact(n-1); }',
                'hint': 'Include a base case to finish recursion.',
                'quiz': 'What must a recursive function have to stop?',
                'correct_answer': 'base case',
            },
            {
                'title': 'Comprehensions',
                'story_py': 'Comprehensions let you build lists from existing data in one short expression.',
                'syntax_py': '[x*2 for x in range(5)]',
                'example_py': '[0,2,4,6,8]',
                'story_java': 'Java streams replicate many of the same patterns for transforming collections.',
                'syntax_java': 'IntStream.range(0,5).map(x->x*2).boxed().collect(Collectors.toList());',
                'hint': 'Comprehensions are concise alternatives to loops.',
                'quiz': 'Which syntax creates a list comprehension in Python?',
                'correct_answer': '[expr for ...]',
            },
            {
                'title': 'Exception Handling',
                'story_py': 'Catching errors let the program recover gracefully instead of crashing.',
                'syntax_py': "try:\n    int('a')\nexcept ValueError:\n    print('not a number')",
                'example_py': 'Catch and handle ValueError.',
                'story_java': 'Java uses try/catch/finally blocks for exceptions.',
                'syntax_java': 'try { Integer.parseInt(s); } catch (NumberFormatException e) { System.out.println("not a number"); }',
                'hint': 'Catch specific exceptions, not all exceptions.',
                'quiz': 'Which block always runs after try in Python?',
                'correct_answer': 'finally',
            },
            {
                'title': 'Modules & Packages',
                'story_py': 'Using modules keeps code organized and re-usable across projects.',
                'syntax_py': 'import math\nmath.sqrt(4)',
                'example_py': 'Use pip to install packages.',
                'story_java': 'Packages group related classes and make imports easy.',
                'syntax_java': 'import java.util.*;',
                'hint': 'Use modules to keep code tidy.',
                'quiz': 'What statement imports code from a module in Python?',
                'correct_answer': 'import',
            },
            {
                'title': 'Virtual Environments',
                'story_py': 'Virtual environments isolate dependencies so projects don\'t conflict.',
                'syntax_py': 'python -m venv venv\nvenv\\Scripts\\activate',
                'example_py': 'pip install requests',
                'story_java': 'Project tools like Maven or Gradle manage dependencies similarly in Java.',
                'syntax_java': '// Use Maven/Gradle to manage dependencies',
                'hint': 'Activate your venv before installing.',
                'quiz': 'Which tool creates a virtual environment in Python?',
                'correct_answer': 'venv',
            },
            {
                'title': 'File Handling (CSV, JSON)',
                'story_py': 'Save your data to JSON to load it later and keep state between runs.',
                'syntax_py': "import json\njson.loads('{\"a\":1}')",
                'example_py': "json.loads('{\"a\":1}') -> {'a':1}",
                'story_java': 'Use libraries to read/write CSV and JSON files in Java.',
                'syntax_java': '// Use Jackson or Gson for JSON parsing',
                'hint': 'JSON is a common format for structured data.',
                'quiz': 'Which module loads JSON strings in Python?',
                'correct_answer': 'json',
            },

            {
                'title': 'Regular Expressions',
                'story_py': 'Use regex to spot patterns like phone numbers quickly in messy text.',
                'syntax_py': "import re\nre.search(r'\\d+', 'abc123')",
                'example_py': 'Find digits inside text.',
                'story_java': 'Java supports regex with java.util.regex for powerful matching.',
                'syntax_java': 'Pattern p = Pattern.compile("\\d+"); Matcher m = p.matcher("abc123");',
                'hint': 'Test your regex on example text before use.',
                'quiz': 'Which module provides regex support in Python?',
                'correct_answer': 're',
            },
        ]

        advanced_topics = [
            {
                'title': 'Object-Oriented Programming',
                'story_py': 'Classes model real things with attributes and methods. They help organize complex programs.',
                'syntax_py': 'class Dog:\n    def __init__(self, name):\n        self.name = name',
                'example_py': "Dog('Rex').name -> 'Rex'",
                'story_java': 'Classes and objects are core to Java; use fields and methods to represent state and behavior.',
                'syntax_java': 'class Dog { String name; Dog(String name) { this.name = name; } }',
                'hint': 'Use self (Python) or this (Java) to refer to instance fields.',
                'quiz': 'What keyword defines a class?',
                'correct_answer': 'class',
            },
            {
                'title': 'Decorators & Generators',
                'story_py': 'Decorators wrap functions to add behavior; generators yield values one at a time for efficiency.',
                'syntax_py': 'def dec(f):\n    def wrapper():\n        return f()',
                'example_py': '(x for x in range(3))',
                'story_java': 'Java has patterns for similar behavior: functional interfaces and iterators provide composable behavior.',
                'syntax_java': '// Use Supplier or Iterator patterns',
                'hint': 'Decorators can add pre/post behavior without changing the original function code.',
                'quiz': 'Which keyword yields a value from a generator in Python?',
                'correct_answer': 'yield',
            },
            {
                'title': 'Concurrency Basics',
                'story_py': 'Concurrency lets programs do many things at once; start with threads or async to avoid blocking the program.',
                'syntax_py': 'import threading\n# or async/await',
                'example_py': 'Start a Thread to run a function.',
                'story_java': 'Java provides threads and executors to run tasks concurrently in larger applications.',
                'syntax_java': 'Thread t = new Thread(() -> { /* work */ }); t.start();',
                'hint': 'Be careful with shared state when using concurrency.',
                'quiz': 'Name one approach to concurrency in Python.',
                'correct_answer': 'threading',
            },
        ]

        number = 1
        # Seed beginner topics (Lesson / Practice / Quiz per topic)
        for topic in b_topics:
            # Lesson
            upsert_level(
                number, 'python', f"{topic['title']} — Lesson", topic['story_py'], topic['syntax_py'], topic['example_py'], topic['hint'], 'Read the lesson and try the practice level.', topic['correct_answer'], 'beginner', xp_map['beginner']
            )
            number += 1
            upsert_level(
                number, 'python', f"{topic['title']} — Practice", f"Practice: Try using the ideas from the lesson about {topic['title'].lower()}.", topic['syntax_py'], topic['example_py'], f"Hint: {topic['hint']}", topic['quiz'], topic['correct_answer'], 'beginner', max(5, int(xp_map['beginner']/2))
            )
            number += 1
            upsert_level(
                number, 'python', f"{topic['title']} — Quiz", f"Quiz time on {topic['title'].lower()}.", '', '', 'Think back to the lesson and practice.', topic['quiz'], topic['correct_answer'], 'beginner', xp_map['beginner']
            )
            number += 1

            # Java versions
            upsert_level(
                number, 'java', f"{topic['title']} — Lesson", topic.get('story_java', topic.get('story_py', '')), topic.get('syntax_java', topic.get('syntax_py', '')), topic.get('example_java', topic.get('example_py', '')), topic.get('hint', ''), 'Read the lesson and try the practice level.', topic.get('correct_answer', ''), 'beginner', xp_map['beginner']
            )
            number += 1
            upsert_level(
                number, 'java', f"{topic['title']} — Practice", f"Practice using {topic['title'].lower()} in Java.", topic.get('syntax_java', topic.get('syntax_py', '')), topic.get('example_java', topic.get('example_py', '')), f"Hint: {topic.get('hint', '')}", topic.get('quiz', ''), topic.get('correct_answer', ''), 'beginner', max(5, int(xp_map['beginner']/2))
            )
            number += 1
            upsert_level(
                number, 'java', f"{topic['title']} — Quiz", f"Quiz time on {topic['title'].lower()}.", '', '', 'Think back to the lesson and practice.', topic['quiz'], topic['correct_answer'], 'beginner', xp_map['beginner']
            )
            number += 1

        # Seed moderate topics (Lesson / Practice / Quiz for both languages)
        for topic in moderate_topics:
            # Python
            upsert_level(number, 'python', f"{topic['title']} — Lesson", topic['story_py'], topic['syntax_py'], topic['example_py'], topic['hint'], 'Review the lesson and try the practice level.', topic['correct_answer'], 'moderate', xp_map['moderate'])
            number += 1
            upsert_level(number, 'python', f"{topic['title']} — Practice", f"Practice: Apply {topic['title'].lower()} to a small task.", topic['syntax_py'], topic['example_py'], f"Hint: {topic['hint']}", topic['quiz'], topic['correct_answer'], 'moderate', max(10, int(xp_map['moderate']/2)))
            number += 1
            upsert_level(number, 'python', f"{topic['title']} — Quiz", f"Quiz: A short question to test your understanding of {topic['title'].lower()}.", '', '', 'Review the lesson and practice before answering.', topic['quiz'], topic['correct_answer'], 'moderate', xp_map['moderate'])
            number += 1
            # Java
            upsert_level(number, 'java', f"{topic['title']} — Lesson", topic.get('story_java', topic.get('story_py', '')), topic.get('syntax_java', topic.get('syntax_py', '')), topic.get('example_java', topic.get('example_py', '')), topic.get('hint', ''), 'Review the lesson and try the practice level.', topic.get('correct_answer', ''), 'moderate', xp_map['moderate'])
            number += 1
            upsert_level(number, 'java', f"{topic['title']} — Practice", f"Practice: Apply {topic['title'].lower()} to a small task in Java.", topic['syntax_java'], topic['example_java'], f"Hint: {topic['hint']}", topic['quiz'], topic['correct_answer'], 'moderate', max(10, int(xp_map['moderate']/2)))
            number += 1
            upsert_level(number, 'java', f"{topic['title']} — Quiz", f"Quiz: A short question to test your understanding of {topic['title'].lower()}.", '', '', 'Review the lesson and practice before answering.', topic['quiz'], topic['correct_answer'], 'moderate', xp_map['moderate'])
            number += 1

        # Seed advanced topics (both languages)
        for topic in advanced_topics:
            upsert_level(number, 'python', f"{topic['title']} — Lesson", topic['story_py'], topic['syntax_py'], topic['example_py'], topic['hint'], 'Read and try the practice challenge.', topic['correct_answer'], 'advanced', xp_map['advanced'])
            number += 1
            upsert_level(number, 'python', f"{topic['title']} — Practice", f"Practice challenge: Implement a small example that uses {topic['title'].lower()}.", topic['syntax_py'], topic['example_py'], f"Hint: {topic['hint']}", topic['quiz'], topic['correct_answer'], 'advanced', max(15, int(xp_map['advanced']/2)))
            number += 1
            upsert_level(number, 'python', f"{topic['title']} — Quiz", f"Advanced quiz: a focused question on {topic['title'].lower()}.", '', '', 'Think about the key idea from the lesson and practice.', topic['quiz'], topic['correct_answer'], 'advanced', xp_map['advanced'])
            number += 1
            upsert_level(number, 'java', f"{topic['title']} — Lesson", topic.get('story_java', topic.get('story_py', '')), topic.get('syntax_java', topic.get('syntax_py', '')), topic.get('example_java', topic.get('example_py', '')), topic.get('hint',''), 'Read and try the practice challenge.', topic.get('correct_answer', ''), 'advanced', xp_map['advanced'])
            number += 1
            upsert_level(number, 'java', f"{topic['title']} — Practice", f"Practice challenge: Implement a small example that uses {topic['title'].lower()} in Java.", topic.get('syntax_java', topic.get('syntax_py', '')), topic.get('example_java', topic.get('example_py', '')), f"Hint: {topic.get('hint','')}", topic.get('quiz',''), topic.get('correct_answer',''), 'advanced', max(15, int(xp_map['advanced']/2)))
            number += 1
            upsert_level(number, 'java', f"{topic['title']} — Quiz", f"Advanced quiz: a focused question on {topic['title'].lower()}.", '', '', 'Think about the key idea from the lesson and practice.', topic['quiz'], topic['correct_answer'], 'advanced', xp_map['advanced'])
            number += 1

        self.stdout.write(self.style.SUCCESS('Seeding complete.'))
