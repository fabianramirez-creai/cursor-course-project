import { Server } from "@modelcontextprotocol/sdk/server/index.js";
import { StdioServerTransport } from "@modelcontextprotocol/sdk/server/stdio.js";

const server = new Server(
  {
    name: "internal-api-server",
    version: "0.1.0",
  },
  {
    capabilities: {
      tools: {},
      resources: {},
    },
  }
);

// Herramienta para obtener métricas
server.setRequestHandler("tools/call", async (request) => {
  if (request.params.name === "get_metrics") {
    const response = await fetch("http://internal-api/metrics");
    const metrics = await response.json();

    return {
      content: [
        {
          type: "text",
          text: JSON.stringify(metrics, null, 2)
        }
      ]
    };
  }
});

// Herramienta para despliegues
server.setRequestHandler("tools/call", async (request) => {
  if (request.params.name === "deploy_service") {
    const { service, version } = request.params.arguments;

    const deployResult = await deployService(service, version);

    return {
      content: [
        {
          type: "text",
          text: `Deployment successful: ${service}@${version}`
        }
      ]
    };
  }
});

async function main() {
  const transport = new StdioServerTransport();
  await server.connect(transport);
}

main();