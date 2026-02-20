from llms.base import model, embeddings

class AgentSelector:
    """Uses embeddings to select the most appropriate agent(s) for a user query"""
    
    def __init__(self, similarity_threshold: float = 0.3, max_agents: int = 1):
        self.embeddings = embeddings
        self.agent_embeddings = {}
        self.similarity_threshold = similarity_threshold
        self.max_agents = max_agents
        self._initialize_agent_embeddings()
        
    def _initialize_agent_embeddings(self):
        """Create embeddings for all agent description"""
        print("Initializing agent embeddings...")
        
        for agent_id, agent_info in AGENTS.items()