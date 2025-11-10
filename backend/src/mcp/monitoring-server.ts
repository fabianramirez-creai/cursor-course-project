import { Server } from "@modelcontextprotocol/sdk/server/index.js";

const server = new Server(
  {
    name: "monitoring-server",
    version: "0.1.0",
  },
  {
    capabilities: {
      tools: {},
      resources: {},
    },
  }
);

server.setRequestHandler("tools/list", async () => {
  return {
    tools: [
      {
        name: "get_system_health",
        description: "Get current system health metrics",
        inputSchema: {
          type: "object",
          properties: {}
        }
      },
      {
        name: "create_alert",
        description: "Create monitoring alert",
        inputSchema: {
          type: "object",
          properties: {
            service: { type: "string" },
            threshold: { type: "number" },
            condition: { type: "string" }
          }
        }
      }
    ]
  };
});