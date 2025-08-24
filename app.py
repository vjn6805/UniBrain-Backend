from flask import Flask,request,jsonify
from translator import compress_query
from ai_response import get_ai_response

app=Flask(__name__)

@app.route("/ask",methods=["POST"])
def ask_question():
    data=request.json
    question=data.get("question")
    if not question:
        return jsonify({"Error":"No question provided"}),400
    
    compressed_query=compress_query(question)
    print(compressed_query)
    final_asnwer=get_ai_response(compressed_query)
    
    
    return jsonify({"answer":final_asnwer})

@app.route("/")
def home():
    return jsonify({"Success":"Unibrain Server is Running \n availabe routes are \n ask"})

if __name__=="__main__":
    app.run(debug=True)