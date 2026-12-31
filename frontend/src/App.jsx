import { useEffect, useState } from "react";
import { api } from "./api";
import Quiz from "./Quiz";

const label = (topic) => topic.replaceAll("-", " ");

export default function App() {
  const [topics, setTopics] = useState([]);
  const [streak, setStreak] = useState(0);
  const [questions, setQuestions] = useState(null);
  const [table, setTable] = useState(null);
  const [error, setError] = useState("");

  async function run(task) {
    setError("");
    try {
      await task();
    } catch (e) {
      setError(e.message);
    }
  }

  // Reload topics and streak whenever we are back on the home screen
  useEffect(() => {
    if (questions) return;
    run(async () => {
      setTopics(await api("/topics"));
      setStreak((await api("/streak")).streak);
    });
  }, [questions]);

  const start = (path) => run(async () => setQuestions(await api(path)));

  function showTable(event) {
    event.preventDefault();
    const number = new FormData(event.target).get("number");
    run(async () => setTable(await api(`/tables/${number}`)));
  }

  return (
    <main>
      <header>
        <h1>Math Practice</h1>
        <span>Streak: {streak} {streak === 1 ? "day" : "days"}</span>
      </header>
      {error && <p className="wrong" role="alert">{error}</p>}
      {questions ? (
        <Quiz questions={questions} onExit={() => setQuestions(null)} />
      ) : (
        <>
          <button className="daily" onClick={() => start("/workout/daily")}>
            Start daily workout (12 questions)
          </button>
          <h2>Practise a topic</h2>
          <div className="topics">
            {topics.map((t) => (
              <button key={t} onClick={() => start(`/questions/${t}`)}>{label(t)}</button>
            ))}
          </div>
          <h2>Multiplication tables</h2>
          <form onSubmit={showTable}>
            <input name="number" type="number" min="1" max="50" required aria-label="Table number" placeholder="1 to 50" />
            <button>Show table</button>
          </form>
          {table && (
            <ul>
              {table.table.map((value, i) => (
                <li key={i}>{table.number} × {i + 1} = {value}</li>
              ))}
            </ul>
          )}
        </>
      )}
    </main>
  );
}
