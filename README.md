
Intelligent Log Anomalizer is a Python-based tool that analyzes production log files to detect unusual patterns and potential anomalies — even when logs do not contain explicit "ERROR" keywords.
 
The tool uses statistical analysis and rare token frequency detection to flag suspicious log entries.

 
- Word frequency analysis
- Rare token detection
- Statistical anomaly detection (Z-score based)
- CLI-based execution
- Logging support
- No external dependencies (Standard Library only)
- Production-ready structure
 

 
anomalizer/
│
├── anomalizer.py
├── sample_logs.txt
├── requirements.txt
└── README.md
 

 
- Python 3.8 or higher
- No external libraries required
 
All modules used are from Python Standard Library.
 

 
Open terminal inside project folder and run:
 
python anomalizer.py sample_logs.txt
 
If Python is installed as python3:
 
python3 anomalizer.py sample_logs.txt
 

 
2025-01-01 10:00:01 INFO User login successful  
2025-01-01 10:00:02 INFO User login successful  
2025-01-01 10:00:05 INFO Payment processed successfully  
2025-01-01 10:00:07 INFO User logout successful  
2025-01-01 10:01:11 Connection reset by peer id=98342 unexpected  
2025-01-01 10:01:12 Memory corruption detected segment=0xFF23  
2025-01-01 10:01:13 INFO User login successful  
 
---

 
ANOMALY SUMMARY

Total anomalies: 2
 
Top anomalous lines:
- (score=3.9821) Connection reset by peer id=98342 unexpected
- (score=4.7210) Memory corruption detected segment=0xFF23
 
---
 

 
1. Tokenizes each log line
2. Builds a frequency model of all tokens
3. Scores each line based on rare token probability
4. Uses Z-score (mean + 2 * standard deviation) to detect outliers
5. Outputs summary of detected anomalies
 
---
 

 
- Frequency building: O(N)
- Scoring lines: O(N)
- Overall complexity: O(N)
 
Where N = number of log lines.
 
---
 

 
- No dynamic code execution
- No shell commands
- Controlled regex usage
- No external dependencies
- Safe file reading
 
---
 

 
- Streaming large file support
- Machine learning based anomaly detection
- REST API wrapper
- Web dashboard
- Docker deployment
- Integration with Elasticsearch
 
---
 
