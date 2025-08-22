# Estate Planning AI - Hackathon Project

An AI-powered estate planning application built with FastAPI and Python that helps clients and advisors optimize estate planning through intelligent asset mapping, tax calculations, and interactive Sankey flow diagrams.

## Features

- **Client Discovery**: AI-driven client intake and asset discovery
- **Asset Mapping**: Intelligent categorization and mapping of client assets
- **Gifting Optimization**: Strategic gifting recommendations to minimize tax burden
- **Interactive Visualizations**: Sankey diagrams showing asset flows and tax implications
- **Document Processing**: PDF parsing and OCR capabilities for financial documents
- **Real-time Updates**: WebSocket support for live dashboard updates

## Project Structure

```
├── agents/                 # AI agents for different estate planning tasks
│   ├── asset_mapping_agent.py
│   ├── client_discovery_agent.py
│   └── gifting_optimization_agent.py
├── api/                    # FastAPI backend
│   ├── main.py
│   ├── routes.py
│   └── websockets.py
├── core/                   # Core business logic
│   ├── config.py
│   ├── models.py
│   └── utils.py
├── frontend/               # Web interface
│   ├── index.html
│   └── advisor_dashboard.html
├── tools/                  # Utility tools
│   ├── document_parser.py
│   ├── flow_diagram_generator.py
│   └── tax_calculator.py
└── demo/                   # Demo scripts
```

## Installation

1. **Clone the repository**:
   ```bash
   git clone <repository-url>
   cd estate-planning-ai-hackathon-sankey
   ```

2. **Install dependencies**:
   ```bash
   python3 -m venv .venv && source .venv/bin/activate
   pip install -r requirements.txt
   ```

3. **Set up environment variables**:
   Create a `.env` file in the root directory:
   ```
   APP_HOST=127.0.0.1
   APP_PORT=8000
   ```

## Running the Application

Start the FastAPI server:
```bash
python run.py
```

The application will be available at:
- Main application: `http://127.0.0.1:8000`
- Client intake form: `http://127.0.0.1:8000/frontend/index.html`
- Advisor dashboard: `http://127.0.0.1:8000/frontend/advisor_dashboard.html`
- API documentation: `http://127.0.0.1:8000/docs`

## Key Components

### AI Agents
- **Client Discovery Agent**: Conducts intelligent client interviews and asset discovery
- **Asset Mapping Agent**: Categorizes and maps client assets for planning purposes
- **Gifting Optimization Agent**: Provides strategic gifting recommendations

### Tools
- **Document Parser**: Extracts text from PDFs and images using OCR
- **Flow Diagram Generator**: Creates interactive Sankey diagrams using Plotly
- **Tax Calculator**: Performs estate and gift tax calculations

### API Features
- RESTful endpoints for all estate planning operations
- WebSocket connections for real-time updates
- Static file serving for frontend assets

## Technology Stack

- **Backend**: FastAPI, Python 3.x
- **Frontend**: HTML, CSS, JavaScript
- **Visualizations**: Plotly.js, NetworkX
- **Document Processing**: PyPDF2, Tesseract OCR
- **Data Handling**: Pandas, Pydantic
- **Real-time Communication**: WebSockets

## Development

This project was built for a hackathon focusing on AI-powered estate planning solutions. It demonstrates the integration of multiple AI agents working together to provide comprehensive estate planning assistance.

## License

This project is for hackathon demonstration purposes.