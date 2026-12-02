\# System Health Monitor



A lightweight Python CLI tool for real-time monitoring of system resources (\*\*CPU\*\*, \*\*RAM\*\*, and \*\*Disk usage\*\*), packaged as a \*\*Docker\*\* container for easy deployment on Linux servers or cloud environments like \*\*Microsoft Azure\*\*.



\## Features

\- Real-time tracking of CPU, Memory, and Disk utilization.

\- Cross-platform support (Linux and Windows).

\- Containerized with Docker for consistent execution across environments.



\## Technologies Used

\- \*\*Python 3.11\*\* (`psutil` library)

\- \*\*Docker\*\*

\- \*\*Linux / Bash\*\*



\## How to Run



\### Option 1: Using Python locally

1\. Clone the repository:

&#x20;  ```bash

&#x20;  git clone https://github.com

&#x20;  cd system-health-monitor

&#x20;  ```

2\. Install dependencies:

&#x20;  ```bash

&#x20;  pip install -r requirements.txt

&#x20;  ```

3\. Run the script:

&#x20;  ```bash

&#x20;  python monitor.py

&#x20;  ```



\### Option 2: Using Docker

1\. Build the Docker image:

&#x20;  ```bash

&#x20;  docker build -t system-health-monitor .

&#x20;  ```

2\. Run the container:

&#x20;  ```bash

&#x20;  docker run --rm system-health-monitor

&#x20;  ```



