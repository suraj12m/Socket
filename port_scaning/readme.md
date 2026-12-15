🔍 Python Multithreaded Port Scanner

A simple and efficient TCP Port Scanner built using Python's socket module and multithreading. This tool scans ports on a target host and identifies which ports are open.

It uses ThreadPoolExecutor to scan multiple ports concurrently, making the scanning process faster and more efficient.

🚀 Features

- TCP Port Scanning
- Multithreading using ThreadPoolExecutor
- Scans ports from 1 to 65535
- Detects open ports
- Socket connection timeout
- Real-time terminal loading animation
- Colored terminal output using ANSI escape codes
- Thread-safe printing using threading.Lock
- Lightweight and easy to use

🛠️ Technologies Used

- Python 3
- Socket Programming
- ThreadPoolExecutor
- Threading
- Itertools

📂 Project Structure

Port-Scanner/

├── port_scanner.py

└── README.md

Repo link:- https://github.com/suraj12m/Socket/tree/main/port_scaning

⚙️ Installation
1. Clone the repository:
   git clone https://github.com/suraj12m/Socket/tree/main/port_scaning.git

3. Navigate to the project directory:
   cd Port-Scanner

5. Run the program: 
   python port_scanner.py

💻 Sample Output

Scanning Target: 127.0.0.1

----------------------------------------

[*] SCANNING /

[+] port 135 : OPEN

[+] port 445 : OPEN

[+] port 3306 : OPEN

[+] port 5000 : OPEN

----------------------------------------

Scanning Completed!

Note: Actual open ports depend on the target system and its running services.
🧠 How It Works

- Socket Module: Creates TCP socket connections to test ports.
- connect_ex(): Attempts to establish a connection and returns 0 if successful.
- ThreadPoolExecutor: Executes multiple port-scanning tasks concurrently.
- threading.Lock: Prevents multiple threads from printing simultaneously.
- threading.Event: Controls the loading animation.
- itertools.cycle(): Creates a continuous spinner animation.
- settimeout(): Sets the connection timeout to 0.5 seconds.

🔐 Security & Ethical Use

This project is developed for educational purposes and cybersecurity learning.

### Scan only systems you own or have explicit permission to test.
### Do not scan unauthorized networks or devices.
### Use this project in your own lab environment.


👨‍💻 Author
```base
Suraj Mandal
B.Tech CSE (Cyber Security) Student
```

⭐ If you find this project useful, consider giving it a star!
Happy Hacking! 🚀
