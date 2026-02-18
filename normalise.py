import re
import logging
import argparse
from collections import Counter, defaultdict
from statistics import mean, stdev
from typing import List, Dict
 
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s"
)
 
class LogAnomalizer:
    def __init__(self, rare_threshold: float = 0.01):
        self.rare_threshold = rare_threshold
        self.token_freq = Counter()
        self.line_scores = []
 
    def tokenize(self, line: str) -> List[str]:
        # Remove timestamps and normalize
        line = re.sub(r"\d{4}-\d{2}-\d{2}.*?\s", "", line)
        tokens = re.findall(r"\b[a-zA-Z0-9_.-]+\b", line.lower())
        return tokens
 
    def build_frequency_model(self, lines: List[str]):
        logging.info("Building token frequency model...")
        for line in lines:
            tokens = self.tokenize(line)
            self.token_freq.update(tokens)
 
        self.total_tokens = sum(self.token_freq.values())
        logging.info(f"Total tokens analyzed: {self.total_tokens}")
 
    def score_line(self, line: str) -> float:
        tokens = self.tokenize(line)
        score = 0.0
        for token in tokens:
            freq = self.token_freq[token] / self.total_tokens
            if freq < self.rare_threshold:
                score += (1 - freq)
        return score
 
    def detect_anomalies(self, lines: List[str]) -> List[Dict]:
        logging.info("Scoring lines for anomalies...")
        scores = []
 
        for line in lines:
            score = self.score_line(line)
            scores.append(score)
            self.line_scores.append((line, score))
 
        avg = mean(scores)
        deviation = stdev(scores) if len(scores) > 1 else 0
 
        anomalies = []
        for line, score in self.line_scores:
            if deviation > 0 and (score - avg) > 2 * deviation:
                anomalies.append({
                    "line": line.strip(),
                    "score": round(score, 4)
                })
 
        logging.info(f"Detected {len(anomalies)} anomalies")
        return anomalies
 
    def summarize(self, anomalies: List[Dict]) -> str:
        if not anomalies:
            return "No significant anomalies detected."
 
        summary = f"""
ANOMALY SUMMARY
----------------
Total anomalies: {len(anomalies)}
 
Top anomalous lines:
"""
        for anomaly in anomalies[:5]:
            summary += f"- (score={anomaly['score']}) {anomaly['line']}\n"
 
        return summary.strip()
 
 
def main():
    parser = argparse.ArgumentParser(description="Intelligent Log Anomalizer")
    parser.add_argument("logfile", help="Path to log file")
    parser.add_argument("--rare", type=float, default=0.01,
                        help="Rare token frequency threshold")
    args = parser.parse_args()
 
    try:
        with open(args.logfile, "r") as f:
            lines = f.readlines()
    except Exception as e:
        logging.error(f"Failed to read file: {e}")
        return
 
    analyzer = LogAnomalizer(rare_threshold=args.rare)
    analyzer.build_frequency_model(lines)
    anomalies = analyzer.detect_anomalies(lines)
    print(analyzer.summarize(anomalies))
 
 
if __name__ == "__main__":
    main()
 $ sudo /usr/local/bin/disk_alert.sh
2026-02-18 14:00:01 - Disk usage high on /var: 85%
2026-02-18 15:00:01 - Disk usage high on /home: 92%
$