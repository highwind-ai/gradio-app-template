# Gradio App Template for Highwind Marketplace

This repository is a starting point for **sellers** who publish Gradio-based solutions on the **Highwind marketplace**. It provides a ready-made UI shell, configuration handling, and Docker packaging so you can focus on your solution logic instead of boilerplate.

## What you get

- A Gradio app with **Server URL** and **API Key** handling built in
- Support for **environment variables** and **URL query parameters**
- A **Dockerfile** for testing your app locally in the same container setup Highwind uses
- Clear `# <<< YOUR CODE HERE >>>` markers showing exactly where to add your code

## Quick start

### 1. Clone and install

```bash
git clone <your-repo-url>
cd gradio-app-template
pip install -r requirements.txt
```

### 2. Set configuration

The app needs a backend **Server URL** to call your solution API. The **API Key** is optional and depends on your API.

**Environment variables:**

```bash
export SERVER_URL=https://your-api.example.com
export API_KEY=your-api-key          # optional
```

**Or URL query parameters** (useful when Highwind passes config at runtime):

```
https://your-app.example.com/?server_url=https://your-api.example.com&api_key=your-api-key
```

Query parameters take priority over environment variables.

### 3. Run locally

```bash
python app.py
```

Open `http://localhost:7860` in your browser.

## Customizing your app

Open `app.py` and look for sections marked `# <<< YOUR CODE HERE >>>`.

### Change the app title

```python
APP_TITLE = "My Gradio App"  # <<< YOUR CODE HERE: change the app title
```

### Add your business logic

Add functions that accept `server_url` and `api_key` as parameters. **Do not** read the module-level `SERVER_URL` / `API_KEY` globals inside functions — they may be overridden by query params at runtime.

```python
def process(file, server_url, api_key):
    response = requests.post(
        f"{server_url}/process",
        headers={"X-Api-Key": api_key},
        files={"file": open(file.name, "rb")},
    )
    response.raise_for_status()
    return response.json()
```

### Build the UI

Add Gradio components inside `main_group` in `app.py`:

```python
with gr.Group(visible=False) as main_group:
    gr.Markdown(f"# {APP_TITLE}")

    file_input = gr.File(label="Upload file")
    submit_button = gr.Button("Submit", variant="primary")
    output_view = gr.Json(label="Result")

    submit_button.click(
        fn=process,
        inputs=[file_input, server_url_state, api_key_input],
        outputs=[output_view],
    )
```

Wire `server_url_state` and `api_key_input` into any event handler that calls your API. These are populated automatically on page load.

### Add dependencies

List any extra Python packages in `requirements.txt`:

```
requests>=2.31.0
your-package>=1.0.0
```

## How configuration works

On every page load, `extract_params` resolves settings in this order:

1. **URL query parameters** — `?server_url=...&api_key=...`
2. **Environment variables** — `SERVER_URL`, `API_KEY`

Behavior:

| Condition | What happens |
|-----------|----------------|
| `server_url` is missing | Error banner is shown; main UI stays hidden |
| `server_url` is set, `api_key` is missing | Main UI is shown; user can enter an API key manually |
| Both are set | Main UI is shown; API key field stays hidden |

This lets Highwind inject configuration when launching your app, while still supporting local development via env vars.

## Testing with Docker

Use the included `Dockerfile` to verify your Gradio app works in a container before publishing. **This is the same Dockerfile Highwind uses for Gradio apps** — there is no separate production Dockerfile to maintain.

Build and run locally:

```bash
docker build -t my-gradio-app .
docker run -p 7860:7860 \
  -e SERVER_URL=https://your-api.example.com \
  -e API_KEY=your-api-key \
  my-gradio-app
```

Open `http://localhost:7860` to confirm the app behaves as expected.

The Dockerfile:

- Uses Python 3.12 on `linux/amd64`
- Binds Gradio to `0.0.0.0:7860` so the container is reachable from your host
- Starts the app with `gradio app.py`

## Adding your app to a Highwind product

When preparing to add your Gradio app as the UI for a product in the Highwind marketplace:

1. **Implement your UI and API integration** in `app.py` following the markers above.
2. **Add all dependencies** to `requirements.txt`.
3. **Test locally** with `python app.py`, using both env vars and query params to match how Highwind will launch your app.
4. **Test with Docker** using the included `Dockerfile` to confirm the app works in the same container setup Highwind uses.
5. **Add the Gradio app to your product** in the Highwind marketplace.

Your app should call the backend URL provided via `server_url` — Highwind will supply this when a buyer runs your product.

## Project structure

```
gradio-app-template/
├── app.py              # Main Gradio app — customize here
├── requirements.txt    # Python dependencies
├── Dockerfile          # Local testing — same image Highwind uses for Gradio apps
└── README.md           # This file
```
