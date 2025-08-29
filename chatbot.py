from transformers import AutoModelForCausalLM, AutoTokenizer, pipeline

# Load DialoGPT model
model_name = "microsoft/DialoGPT-small"
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModelForCausalLM.from_pretrained(model_name)

chatbot = pipeline("text-generation", model=model, tokenizer=tokenizer)

def get_response(user_input):
    # Generate reply
    response = chatbot(user_input, max_length=100, do_sample=True, top_k=50, top_p=0.95)
    return response[0]["generated_text"]
