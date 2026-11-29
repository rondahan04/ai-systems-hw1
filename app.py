import gradio as gr
from loop import answer_question
from actor import ACTOR_MODEL
from critic import CRITIC_MODEL
from styles import CSS, JS, EXAMPLES


def clean_history(history):
    # Gradio adds extra keys (metadata, options) and may send the content as a list of parts.
    # Keep only the role and the plain text.
    cleaned = []
    for h in history:
        content = h["content"]
        if isinstance(content, list):
            content = " ".join(part["text"] for part in content if isinstance(part, dict) and "text" in part)
        cleaned.append({"role": h["role"], "content": content})
    return cleaned


def chat(message, history):
    # The history holds only the user messages and the final answers that were shown.
    # Drafts and feedback go to the review log, not to the chat.
    reply, record = answer_question(message, clean_history(history))
    return reply, record


if __name__ == "__main__":
    with gr.Blocks(title="Ron Dahan - Digital Twin") as demo:
        log_box = gr.JSON(label="יומן בדיקה - השאלה האחרונה (טיוטות, החלטות המעריך ומשוב)", render=False)

        gr.ChatInterface(
            chat,
            examples=EXAMPLES,
            title="הצ׳אט האישי של רון דהן",
            description=f"תאום דיגיטלי עם מעריך תשובות. יוצר: {ACTOR_MODEL} | מעריך: {CRITIC_MODEL}",
            chatbot=gr.Chatbot(show_label=False, rtl=True, height=650),
            textbox=gr.Textbox(placeholder="כתבו שאלה...", rtl=True),
            additional_outputs=[log_box],
        )

        with gr.Accordion("יומן בדיקה", open=False):
            log_box.render()

    demo.launch(css=CSS, js=JS, theme=gr.themes.Base(), inbrowser=True)
