# Math MCP Server

This is a FastMCP server that provides a tool for adding two numbers.

## Setup

1. Clone the repository:
   ```
   git clone https://github.com/yourusername/math-mcp.git
   cd math-mcp
   ```

2. Install dependencies:
   ```
   pip install -r requirements.txt
   ```

3. Run the server:
   ```
   python -m module
   ```

The server will start running on `http://localhost:8000`.

## Usage

To add two numbers, send a POST request to the `/add` endpoint with a JSON payload containing the two numbers:

```
POST /add
{
    "a": 5,
    "b": 3
}
```

The server will respond with the result:

```
{
    "result": 8
}
```

## Docker

To run the server using Docker:

1. Build the Docker image:
   ```
   docker build -t math-mcp .
   ```

2. Run the container:
   ```
   docker run -p 8000:8000 math-mcp
   ```

The server will be accessible at `http://localhost:8000`.

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

This project is open source and available under the [MIT License](LICENSE).
```

These files create a basic FastMCP server with a tool for adding two numbers. The server uses FastAPI and can be run locally or within a Docker container. The project structure follows best practices and includes necessary configuration files for development and deployment.