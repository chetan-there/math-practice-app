import { useState } from "react";
import { api } from "./api";

export default function Quiz({ questions, onExit }) {
  const [index, setIndex] = useState(0);
  const [answer, setAnswer] = useState("");
  const [result, setResult] = useState(null);
  const [score, setScore] = useState(0);
  const [error, setError] = useState("");
  const [busy, setBusy] = useState(false);

  if (index === questions.length) {
    return (
      <section>
        <h2>You got {score} of {questions.length}</h2>
        <button onClick={onExit}>Back to topics</button>
      </section>
    );
  }
  const question = questions[index];

  async function submit(event) {
    event.preventDefault();
    if (result) {
      setIndex(index + 1);
      setAnswer("");
      setResult(null);
      return;
    }
    if (!answer.trim() || busy) return;
    setBusy(true);
    setError("");
    try {
      const data = await api("/answers", { id: question.id, answer });
      setResult(data);
      if (data.correct) setScore(score + 1);
    } catch (e) {
      setError(e.message);
    }
    setBusy(false);
  }

  return (
    <section>
      <p>Question {index + 1} of {questions.length}</p>
      <h2 className="sum">{question.question}</h2>
      <form onSubmit={submit}>
        <input key={index} autoFocus aria-label="Your answer" value={answer}
          readOnly={!!result} onChange={(e) => setAnswer(e.target.value)} />
        <button disabled={busy}>{result ? "Next" : "Check"}</button>
      </form>
      <p role="status" className={result?.correct ? "right" : "wrong"}>
        {error || (result && (result.correct ? "Correct" : `Answer: ${result.answer}`))}
      </p>
      <button className="link" onClick={onExit}>Quit</button>
    </section>
  );
}
