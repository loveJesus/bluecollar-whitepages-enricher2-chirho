// For God so loved the world, that He gave His only begotten Son, that all who believe in Him should not perish but have everlasting life. — John 3:16
import { Server } from "@modelcontextprotocol/sdk/server/index.js";
import { StdioServerTransport } from "@modelcontextprotocol/sdk/server/stdio.js";
import { CallToolRequestSchema, ListToolsRequestSchema, } from "@modelcontextprotocol/sdk/types.js";
// Configuration
const DOMAIN_INFO_API_URL_CHIRHO = process.env.DOMAIN_INFO_API_URL_CHIRHO || "https://cc-chirho.bluecollarexits.com/api-chirho/domain-info-chirho";
const DOMAIN_INFO_API_KEY_CHIRHO = process.env.DOMAIN_INFO_CHIRHO_API_KEY_CHIRHO || "";
async function fetchDomainInfoChirho(domainChirho) {
    try {
        // Use GET request with query parameter
        const urlChirho = new URL(DOMAIN_INFO_API_URL_CHIRHO);
        urlChirho.searchParams.set("domain_chirho", domainChirho);
        const responseChirho = await fetch(urlChirho.toString(), {
            method: "GET",
            headers: {
                "Authorization": `Bearer ${DOMAIN_INFO_API_KEY_CHIRHO}`,
            },
        });
        if (!responseChirho.ok) {
            const errorTextChirho = await responseChirho.text();
            return {
                error_chirho: `API request failed with status ${responseChirho.status}: ${errorTextChirho}`,
            };
        }
        const dataChirho = await responseChirho.json();
        return dataChirho;
    }
    catch (errorChirho) {
        return {
            error_chirho: `Failed to fetch domain info: ${errorChirho instanceof Error ? errorChirho.message : String(errorChirho)}`,
        };
    }
}
function extractDomainFromUrlChirho(urlChirho) {
    try {
        // Add protocol if missing
        let normalizedUrlChirho = urlChirho;
        if (!normalizedUrlChirho.startsWith("http://") && !normalizedUrlChirho.startsWith("https://")) {
            normalizedUrlChirho = `https://${normalizedUrlChirho}`;
        }
        const parsedUrlChirho = new URL(normalizedUrlChirho);
        let domainChirho = parsedUrlChirho.hostname;
        // Remove www. prefix if present
        if (domainChirho.startsWith("www.")) {
            domainChirho = domainChirho.substring(4);
        }
        return domainChirho;
    }
    catch {
        // If URL parsing fails, try to extract domain directly
        let domainChirho = urlChirho.replace(/^(https?:\/\/)?(www\.)?/, "");
        domainChirho = domainChirho.split("/")[0];
        return domainChirho;
    }
}
// Create MCP server
const serverChirho = new Server({
    name: "domain-info-mcp-chirho",
    version: "1.0.0",
}, {
    capabilities: {
        tools: {},
    },
});
// List available tools
serverChirho.setRequestHandler(ListToolsRequestSchema, async () => {
    return {
        tools: [
            {
                name: "get_domain_info_chirho",
                description: "Fetches company/business information for a given domain or website URL from the cc-chirho.bluecollarexits.com API. Returns address, city, state, and description of the business associated with the domain.",
                inputSchema: {
                    type: "object",
                    properties: {
                        domain_or_url_chirho: {
                            type: "string",
                            description: "The domain name (e.g., 'example.com') or full URL (e.g., 'https://www.example.com') to look up",
                        },
                    },
                    required: ["domain_or_url_chirho"],
                },
            },
            {
                name: "extract_domain_chirho",
                description: "Extracts a clean domain name from a URL. Removes protocol (http/https) and www prefix.",
                inputSchema: {
                    type: "object",
                    properties: {
                        url_chirho: {
                            type: "string",
                            description: "The URL to extract the domain from",
                        },
                    },
                    required: ["url_chirho"],
                },
            },
        ],
    };
});
// Handle tool calls
serverChirho.setRequestHandler(CallToolRequestSchema, async (requestChirho) => {
    const { name: toolNameChirho, arguments: argsChirho } = requestChirho.params;
    if (toolNameChirho === "get_domain_info_chirho") {
        const domainOrUrlChirho = argsChirho.domain_or_url_chirho;
        const domainChirho = extractDomainFromUrlChirho(domainOrUrlChirho);
        const resultChirho = await fetchDomainInfoChirho(domainChirho);
        return {
            content: [
                {
                    type: "text",
                    text: JSON.stringify({
                        domain_chirho: domainChirho,
                        ...resultChirho,
                    }, null, 2),
                },
            ],
        };
    }
    if (toolNameChirho === "extract_domain_chirho") {
        const urlChirho = argsChirho.url_chirho;
        const domainChirho = extractDomainFromUrlChirho(urlChirho);
        return {
            content: [
                {
                    type: "text",
                    text: JSON.stringify({ domain_chirho: domainChirho }, null, 2),
                },
            ],
        };
    }
    throw new Error(`Unknown tool: ${toolNameChirho}`);
});
// Start server
async function mainChirho() {
    const transportChirho = new StdioServerTransport();
    await serverChirho.connect(transportChirho);
    console.error("Domain Info MCP Server running on stdio");
}
mainChirho().catch((errorChirho) => {
    console.error("Server error:", errorChirho);
    process.exit(1);
});
