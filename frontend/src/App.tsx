import { useState } from "react";
import {
  Bot,
  GitBranch,
  Activity,
  Send,
  Search,
  ChartNoAxesCombined,
  FilePenLine,
  ShieldCheck,
  Workflow,
  Sparkles,
  ArrowUpRight,
  Clock3,
  CheckCircle2,
  LoaderCircle,
  FileText,
} from "lucide-react";

const API_URL = import.meta.env.VITE_API_URL || "http://127.0.0.1:8000";

type WorkflowResult = {
  status: string;
  message: string;
  task_id: string;
  task: string;
  workflow_status: string;
  research: string;
  analysis: string;
  report: string;
  review: string;
};

const agents = [
  {
    number: "01",
    name: "Orchestrator",
    description: "Coordinates the workflow execution.",
    icon: Workflow,
    color: "coral",
  },
  {
    number: "02",
    name: "Research",
    description: "Generates relevant research findings.",
    icon: Search,
    color: "teal",
  },
  {
    number: "03",
    name: "Analysis",
    description: "Extracts insights and identifies patterns.",
    icon: ChartNoAxesCombined,
    color: "coral",
  },
  {
    number: "04",
    name: "Writer",
    description: "Creates structured reports and deliverables.",
    icon: FilePenLine,
    color: "teal",
  },
  {
    number: "05",
    name: "Review",
    description: "Checks quality and completeness.",
    icon: ShieldCheck,
    color: "coral",
  },
];

const resultSections = [
  { key: "research", title: "Research Findings" },
  { key: "analysis", title: "Analysis" },
  { key: "report", title: "Final Report" },
  { key: "review", title: "Review Feedback" },
] as const;

export default function App() {
  const [task, setTask] = useState("");
  const [loading, setLoading] = useState(false);
  const [message, setMessage] = useState("");
  const [messageType, setMessageType] = useState("");
  const [result, setResult] = useState<WorkflowResult | null>(null);

  const handleSubmit = async () => {
    if (!task.trim()) {
      setMessage("Please enter a task first.");
      setMessageType("error");
      return;
    }

    setLoading(true);
    setMessage("");
    setMessageType("");
    setResult(null);

    try {
      const response = await fetch(`${API_URL}/api/tasks`, {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({
          task: task.trim(),
        }),
      });

      const data = await response.json();

      if (!response.ok || data.status !== "success") {
        throw new Error(
          data.detail || data.message || "Unable to execute workflow."
        );
      }

      setResult(data as WorkflowResult);
      setMessage(data.message);
      setMessageType("success");
      setTask("");
    } catch (error) {
      setMessage(
        error instanceof Error
          ? error.message
          : "Unable to connect to the backend."
      );
      setMessageType("error");
    } finally {
      setLoading(false);
    }
  };

  const reviewScore =
  result?.review.match(
    /QUALITY\s*SCORE:?\*{0,2}\s*([\d.]+)\s*\/\s*10/i
  )?.[1];

const reviewApproved =
  result?.review.match(
    /REVIEW\s*STATUS:?\*{0,2}\s*(APPROVED|NEEDS REVISION)/i
  )?.[1];
  const agentStatus = (name: string) => {
    if (loading) return "Processing";
    if (result) return "Completed";
    return "Ready";
  };

  return (
    <main className="shell">
      <aside className="sidebar">
        <div className="brand">
          <Bot size={26} />
          <span>
           SynapseFlow <strong>AI</strong>
          </span>
        </div>

        <p className="nav active">
          <Activity size={17} /> Overview
        </p>
        <p className="nav">
          <GitBranch size={17} /> Workflows
        </p>

        <div className="sidebar-bottom">
          <div className="sidebar-note">
            <Sparkles size={18} />
            <p>Five intelligent agents. One connected workflow.</p>
          </div>
          <small>SYNAPSEFLOW AI · V1.0</small>
        </div>
      </aside>

      <section className="content">
        <header>
          <div>
            <p className="eyebrow">MULTI-AGENT WORKSPACE</p>
            <h1>Make AI work together.</h1>
            <p className="muted">
              Plan, coordinate, and monitor intelligent agents
              from one workspace.
            </p>
          </div>

          <span className="status">
            <i /> System ready
          </span>
        </header>

        <section className="hero">
          <div className="hero-heading">
            <div>
              <p className="eyebrow">NEW WORKFLOW</p>
              <h2>What would you like your agents to accomplish?</h2>
              <p className="muted">
               Describe a task. SynapseFlow will turn it into a coordinated
workflow.
              </p>
            </div>

            <div className="hero-icon">
              <Sparkles size={30} />
            </div>
          </div>

          <div className="taskbox">
            <textarea
              value={task}
              onChange={(event) => setTask(event.target.value)}
              placeholder="Example: Research Generative AI trends and prepare a technical report..."
              disabled={loading}
            />

            <div className="taskbox-bottom">
              <span className="muted">
                <Clock3 size={14} /> Multi-agent execution
              </span>

              <button onClick={handleSubmit} disabled={loading}>
                {loading ? (
                  <LoaderCircle size={16} className="spin" />
                ) : (
                  <Send size={16} />
                )}
                {loading ? "Executing..." : "Create workflow"}
              </button>
            </div>
          </div>

          {message && (
            <div
              className={`workflow-message ${messageType}`}
              role="status"
            >
              {messageType === "success" ? "✓ " : "⚠ "}
              {message}
            </div>
          )}
        </section>

        <section className="agent-section">
          <div className="section-heading">
            <div>
              <p className="eyebrow">YOUR AI TEAM</p>
              <h2>Meet your agents</h2>
              <p className="muted">
                Five specialized agents working together.
              </p>
            </div>

            <span className="agent-count">05 AGENTS</span>
          </div>

          <section className="cards">
            {agents.map((agent) => {
              const Icon = agent.icon;
              const status = agentStatus(agent.name);

              return (
                <article
                  className={`agent-card ${agent.color}`}
                  key={agent.number}
                >
                  <div className="agent-card-top">
                    <div className="agent-icon">
                      <Icon size={23} />
                    </div>
                    <span className="agent-number">{agent.number}</span>
                  </div>

                  <h3>{agent.name} Agent</h3>
                  <p className="muted">{agent.description}</p>

                  <div className="agent-card-footer">
                    {loading ? (
                      <LoaderCircle size={13} className="spin" />
                    ) : result ? (
                      <CheckCircle2 size={13} />
                    ) : (
                      <span className="ready-dot" />
                    )}
                    <small>{status}</small>
                    <ArrowUpRight size={16} />
                  </div>
                </article>
              );
            })}
          </section>
        </section>

        {result && (
          <section className="results-section">
            <div className="section-heading">
              <div>
                <p className="eyebrow">WORKFLOW OUTPUT</p>
                <h2>Execution results</h2>
                <p className="muted">{result.task}</p>
              </div>

              <span className="agent-count">
                {result.workflow_status.toUpperCase()}
              </span>
            </div>

            <div className="result-summary">
              <div>
                <small>Task ID</small>
                <p>{result.task_id}</p>
              </div>

              <div>
                <small>Review status</small>
                <p>{reviewApproved || "Not available"}</p>
              </div>

              <div>
                <small>Quality score</small>
                <p>{reviewScore ? `${reviewScore}/10` : "Not available"}</p>
              </div>
            </div>

            <div className="result-panels">
              {resultSections.map((section) => (
                <details
                  className="result-panel"
                  key={section.key}
                  open={section.key === "report"}
                >
                  <summary>
                    <span>
                      <FileText size={17} />
                      {section.title}
                    </span>
                    <ArrowUpRight size={16} />
                  </summary>

                  <pre>{result[section.key]}</pre>
                </details>
              ))}
            </div>
          </section>
        )}

        <footer>
         SynapseFlow AI · Intelligent workflows, connected.
        </footer>
      </section>
    </main>
  );
}