from flask import Flask, request, jsonify
import requests

app = Flask(__name__)

@app.route('/numbers', methods=['GET'])
def get_numbers():
    urls = request.args.getlist('url')

    result = set()

    for url in urls:
        try:
            response = requests.get(url, timeout=0.5)

            if response.status_code == 200:
                data = response.json()

                if "numbers" in data:
                    for num in data["numbers"]:
                        result.add(num)

        except:
            continue

    final_numbers = sorted(list(result))

    return jsonify({"numbers": final_numbers}), 200


if __name__ == '__main__':
    app.run(port=5000, debug=True)