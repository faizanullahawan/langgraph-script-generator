# LangGraph AI Script Generator

An AI-powered LangGraph pipeline that transforms raw user text into a polished script and finally translates it into natural Hinglish.

## Features

- Grammar correction
- Tone refinement
- Script generation
- Hinglish translation
- Built using LangGraph
- Powered by Groq Llama 3.3 70B

## Workflow

Raw Input
↓
Editor Node
↓
Script Writer Node
↓
Translator Node
↓
Final Output

## Tech Stack

- Python
- LangGraph
- LangChain
- Groq API
- Llama 3.3 70B

## Installation

```bash
git clone https://github.com/yourusername/langgraph-script-generator.git

cd langgraph-script-generator

pip install -r requirements.txt
```

Create a `.env` file

```env
GROQ_API_KEY=your_api_key
```

Run

```bash
python main.py
```

## Example Input

```
AI Agents are the future of tech they can think plan and take action
```

## Output

```
AI agents technology ka future hain...
```

## Project Architecture

```
START
   │
Editor Node
   │
Script Writer Node
   │
Translator Node
   │
 END
```

## License

MIT