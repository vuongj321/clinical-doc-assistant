from mcp.server.fastmcp import FastMCP
import fhir

mcp = FastMCP("clinical-documentation-assistant")

@mcp.tool()
def get_patient(patient_id: str) -> dict:
    return fhir.get_patient(patient_id)


if __name__ == "__main__":
    mcp.run()