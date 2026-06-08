"""
Gradio App Template
===================
How to use this template:

1. Set your environment variables (or pass as query params):
       SERVER_URL=https://your-api.example.com
       API_KEY=your-api-key

2. Replace every section marked  # <<< YOUR CODE HERE >>>
   with your own logic.

3. Add any extra Gradio components inside `main_group`.

4. Wire up button/event handlers inside `main_group` using
   `server_url_state` and `api_key_input` as inputs where the API
   key / server URL are needed.

Query-param support (works out of the box):
   https://your-space.hf.space/?server_url=https://...&api_key=...
"""

import os

import gradio as gr
import requests  # remove if not needed

# ---------------------------------------------------------------------------
# Configuration
# ---------------------------------------------------------------------------

SERVER_URL = os.getenv("SERVER_URL", None)
API_KEY = os.getenv("API_KEY", None)

APP_TITLE = "My Gradio App"  # <<< YOUR CODE HERE: change the app title


# ---------------------------------------------------------------------------
# Core logic
# ---------------------------------------------------------------------------
# <<< YOUR CODE HERE: add your functions below.
#
# Guidelines:
#  - Accept `server_url` and `api_key` as function parameters; do NOT read
#    the module-level globals inside functions (they may be overridden via
#    query params at runtime).
#  - Return values that map directly to Gradio output components.
#
# Example:
#
# def process(file, server_url, api_key):
#     response = requests.post(
#         f"{server_url}/process",
#         headers={"X-Api-Key": api_key},
#         files={"file": open(file.name, "rb")},
#     )
#     response.raise_for_status()
#     return response.json()


def clear_fields():
    """Reset all input / output components. Extend the return tuple to match
    the `outputs` list in `clear_button.click`."""
    return (None,)  # <<< YOUR CODE HERE: one None per output component


# ---------------------------------------------------------------------------
# Parameter extraction  (do not modify)
# ---------------------------------------------------------------------------


def extract_params(request: gr.Request):
    """
    Runs on every page load via `demo.load`.

    Resolves `server_url` and `api_key` from (in priority order):
      1. URL query parameters  (?server_url=...&api_key=...)
      2. Environment variables (SERVER_URL / API_KEY)

    Returns updates for:
      server_url_state, api_key_input, main_group, error_display
    """
    s_url = request.query_params.get("server_url") or SERVER_URL
    a_key = request.query_params.get("api_key") or API_KEY
    has_url = s_url is not None

    error_text = (
        "**Configuration error:** Server URL is not set. "
        "Please define the `SERVER_URL` environment variable "
        "or pass `?server_url=<url>` as a query parameter."
        if not has_url
        else ""
    )

    return (
        s_url,                                          # → server_url_state
        gr.update(value=a_key, visible=a_key is None), # → api_key_input (shown only when no key found)
        gr.update(visible=has_url),                    # → main_group
        gr.update(value=error_text, visible=not has_url), # → error_display
    )


# ---------------------------------------------------------------------------
# Gradio UI
# ---------------------------------------------------------------------------


with gr.Blocks(
    title=APP_TITLE,
    theme=gr.themes.Default(
        primary_hue=gr.themes.colors.blue,
        secondary_hue=gr.themes.colors.sky,
    ),
    # <<< YOUR CODE HERE: add custom CSS if needed
    # css="...",
) as demo:

    # --- Hidden state (populated by extract_params on load) ----------------
    server_url_state = gr.State(value=None)
    api_key_input = gr.Textbox(
        value=None,
        visible=False,
        label="API Key",
        placeholder="Enter your API key here",
    )

    # --- Error banner (shown when server_url is missing) -------------------
    error_display = gr.Markdown(value="", visible=False)

    # --- Main UI (hidden until extract_params confirms server_url exists) --
    with gr.Group(visible=False) as main_group:
        gr.Markdown(f"# {APP_TITLE}")
        
        # <<< YOUR CODE HERE: add your UI components below.
        #
        # Tips:
        #  - Pass `server_url_state` and `api_key_input` as inputs to any
        #    button/event that calls your API.
        #  - `api_key_input` is also rendered here so the user can enter a
        #    key manually when none was found in env / query params.
        #
        # Example layout:
        #
        # file_input = gr.File(label="Upload file")
        # submit_button = gr.Button("Submit", variant="primary")
        # output_view = gr.Json(label="Result")
        #
        # submit_button.click(
        #     fn=process,
        #     inputs=[file_input, server_url_state, api_key_input],
        #     outputs=[output_view],
        # )
        #
        # clear_button = gr.Button("Clear")
        # clear_button.click(
        #     fn=clear_fields,
        #     outputs=[file_input, output_view],
        # )

    # --- Wire page-load extraction -----------------------------------------
    demo.load(
        extract_params,
        inputs=None,
        outputs=[server_url_state, api_key_input, main_group, error_display],
    )


if __name__ == "__main__":
    demo.launch()
