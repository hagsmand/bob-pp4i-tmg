import { useState } from 'react';
import './App.css';

export default function App() {
  const [minutes, setMinutes] = useState('130');
  const [receipt, setReceipt] = useState('0');
  const [member, setMember] = useState('N');
  const [fee, setFee] = useState(null);
  const [message, setMessage] = useState('');

  async function check(event) {
    event.preventDefault();
    setFee(null);
    setMessage('');
    try {
      const query = new URLSearchParams({ minutes, receipt, member });
      const response = await fetch(`/api/fee?${query}`);
      const answer = await response.json();
      if (answer.returnCode === '0') {
        setFee(answer.fee);
      } else {
        setMessage('Please check the minutes, the receipt and the member code.');
      }
    } catch {
      setMessage('The fee service does not answer. Is it running on port 3001?');
    }
  }

  return (
    <main className="card">
      <h1>Demo Mall car park</h1>
      <p className="lead">How much is my parking?</p>
      <form onSubmit={check}>
        <label>
          Minutes parked
          <input type="number" min="0" value={minutes} onChange={(e) => setMinutes(e.target.value)} />
        </label>
        <label>
          Shop receipts (baht)
          <input type="number" min="0" value={receipt} onChange={(e) => setReceipt(e.target.value)} />
        </label>
        <label>
          Member
          <select value={member} onChange={(e) => setMember(e.target.value)}>
            <option value="N">No card</option>
            <option value="S">Silver</option>
            <option value="G">Gold</option>
          </select>
        </label>
        <button type="submit">Show my fee</button>
      </form>
      {fee !== null && (
        <p className="answer" role="status">
          {fee === 0 ? 'Free' : `${fee} baht`}
        </p>
      )}
      {message && (
        <p className="problem" role="alert">
          {message}
        </p>
      )}
    </main>
  );
}
