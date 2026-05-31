import os
from pydantic import BaseModel
from crewai import Agent, Task, Crew, Process, LLM
from crewai.flow.flow import Flow, listen, start
from dark_store_engine.tools import generate_product_image
import yaml

class StoreState(BaseModel):
    found_trend: str = ""
    product_specs: str = ""

class DarkStoreFlow(Flow[StoreState]):

    def _load_yaml_config(self, filename: str) -> dict:
        base_path = os.path.dirname(os.path.abspath(__file__))
        target_path = os.path.normpath(os.path.join(base_path, "crews", "content_crew", "config", filename))
        with open(target_path, 'r') as file:
            return yaml.safe_load(file)

    def _get_gemini_brain(self) -> LLM:
        """
        Initializes the Gemini model instance.
        We use gemini-2.5-flash because it is built for fast agent loops.
        """
        return LLM(
            model="gemini/gemini-2.5-flash",
            api_key=os.getenv("GEMINI_API_KEY"),
            temperature=0.7
        )

    @start()
    def discover_trend(self):
        print("\n=== Step 1: Initializing Gemini Trend Scout ===")
        
        agents_config = self._load_yaml_config("agents.yaml")
        tasks_config = self._load_yaml_config("tasks.yaml")
        gemini_llm = self._get_gemini_brain()

        # We inject the gemini_llm object straight into the agent profile
        scout_agent = Agent(
            config=agents_config['trend_scout'],
            llm=gemini_llm,
            verbose=True
        )

        scout_task = Task(
            config=tasks_config['scout_trends_task'],
            agent=scout_agent
        )

        trend_crew = Crew(
            agents=[scout_agent],
            tasks=[scout_task],
            process=Process.sequential
        )

        result = trend_crew.kickoff()
        self.state.found_trend = str(result)
        return self.state.found_trend

    @listen(discover_trend)
    def design_product(self, trend_input):
        print(f"\n=== Step 2: Gemini Creative Director Formulating Assets ===")
        
        agents_config = self._load_yaml_config("agents.yaml")
        tasks_config = self._load_yaml_config("tasks.yaml")
        gemini_llm = self._get_gemini_brain()

        director_agent = Agent(
            config=agents_config['creative_director'],
            llm=gemini_llm,
            tools=[generate_product_image],  # Forcing execution mapping
            verbose=True
        )

        design_task = Task(
            config=tasks_config['generate_product_assets_task'],
            agent=director_agent
        )

        design_crew = Crew(
            agents=[director_agent],
            tasks=[design_task],
            process=Process.sequential
        )

        final_assets = design_crew.kickoff()
        self.state.product_specs = str(final_assets)
        
        # === NEW PRODUCTION ADDITION: AUTOMATED FILE WRITER ===
        print("\n=== Step 3: Pipelining Assets to Disk Storage ===")
        output_file_path = "product_catalog_entry.md"
        
        with open(output_file_path, "w", encoding="utf-8") as file:
            file.write(self.state.product_specs)
            
        print(f"[System Success] Catalog spec sheet generated locally: {output_file_path}")
        print("\n=== Engine Cycle Complete ===")
        return self.state.product_specs

def kickoff():
    dark_store_flow = DarkStoreFlow()
    dark_store_flow.kickoff()

if __name__ == "__main__":
    kickoff()