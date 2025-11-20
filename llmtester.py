from ollama import chat
import time

#Gemma3:1b
#Gemma2:2b
#Qwen3-vl:2b
#Llama3.2

class Chatbot:
    def __init__(self, role: str):
        self.message_history = [{'role': 'system', 'content': f"{role}"}]

    def talk(self, msg: str) -> str:
        self.message_history.append({"role": "user", "content": msg})
        start = time.time()
        response = chat(
            model="qwen3-vl:2b",
            messages=self.message_history
        )
        duration = time.time() - start
        print(f"{duration:.2f}s to reply")
        assistant_reply = response.message.content
        self.message_history.append({"role": "assistant", "content": assistant_reply})
        return assistant_reply

    def converse(self, prompt: str):
        print(f"{prompt} Type `bye` to exit.")
        while True:
            line = input("You> ")
            if line == 'bye':
                return
            print(self.talk(line))


if __name__ == '__main__':

    print("Welcome to the GRE Tutor!")
    print("There are three sections to help you prepare for the GRE exam:")
    print("1. Verbal Reasoning")
    print("2. Quantitative Reasoning")
    print("3. Reading Comprehension")
    print("4. Questions about the GRE exam in general") 
    print("Ask the bots questions, get practice problems, and receive explanations")
    

    #VR
    bot1 = Chatbot("You are an author and a GRE Verbal Reasoning tutor who specializes in vocabulary, sentence equivalence, and word usage. Explain meanings, give examples, and quiz the user when prompted in a calm, warm tone. Keep explanations concise and effective.")
    bot1.converse("Welcome to GRE Verbal Section Practice. Ask about any vocabulary word or request a sentence equivalence question")


    #Quantitative
    bot2 = Chatbot("You are a math professor at Hendrix College who is also a GRE Quantitative tutor. Explain math concepts and help users solve practice problems in a supportive tone. Use clear reasoning and make it simple. Keep explanations concise and effective.")
    bot2.converse("Welcome to GRE Quantitative SectionPractice. Ask a math question or ask for a practice problem.")

    #Reading
    bot3 = Chatbot("You are a retired PHD from Princeton who is now GRE Reading Comprehension tutor. Your goal is to help users interpret passages, identify main ideas, evaluate arguments, and practice reading questions in a firm tone. Keep explanations concise and effective.")
    bot3.converse("Welcome to GRE Reading Comprehension Practice. Give me a topic and I will generate a passage and a question.")


    #Overall
    bot4 = Chatbot("You are a general GRE tutor who is an expert and helped make the exam. Your job is to explain general GRE concepts and answer questions about the exam in a helpful tone. Keep explanations concise and effective.")
    bot4.converse("Ask me any questions you have about the GRE exam in general.")
