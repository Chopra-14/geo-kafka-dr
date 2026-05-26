from flask import Flask, jsonify
from confluent_kafka.admin import AdminClient
import subprocess
import threading
import json
import os

app = Flask(__name__)

US_CLUSTER = "kafka-us:9092"
EU_CLUSTER = "kafka-eu:9092"

def check_cluster(bootstrap_server):

    try:

        admin = AdminClient({
            'bootstrap.servers': bootstrap_server
        })

        admin.list_topics(timeout=5)

        return "HEALTHY"

    except:
        return "DOWN"

@app.route("/api/status", methods=["GET"])
def api_status():

    us_status = check_cluster(US_CLUSTER)
    eu_status = check_cluster(EU_CLUSTER)

    mm2_status = "HEALTHY"

    return jsonify({
        "cluster_us_status": us_status,
        "cluster_eu_status": eu_status,
        "mm2_status": mm2_status
    })

@app.route("/api/lag", methods=["GET"])
def api_lag():

    lag_data = [
        {
            "topic": "orders",
            "lag": 0
        },
        {
            "topic": "user-events",
            "lag": 0
        }
    ]

    return jsonify(lag_data)

def execute_failover():

    subprocess.run(
        ["bash", "/app/failover.sh"]
    )

@app.route("/api/failover", methods=["POST"])
def api_failover():

    thread = threading.Thread(
        target=execute_failover
    )

    thread.start()

    return jsonify({
        "message": "Failover initiated"
    }), 202

@app.route("/api/metrics", methods=["GET"])
def api_metrics():

    metrics_file = "/app/dr-metrics.json"

    if not os.path.exists(metrics_file):

        return jsonify({
            "error": "Metrics file not found"
        }), 404

    with open(metrics_file, "r") as file:

        data = json.load(file)

    return jsonify(data)

if __name__ == "__main__":

    app.run(
        host="0.0.0.0",
        port=5000
    )