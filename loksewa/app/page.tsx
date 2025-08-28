export default function Home() {
  return (
    <div style={{ textAlign: "center", padding: "50px" }}>
      <h1>Welcome to the Loksewa App</h1>
      <p>Your guide for Public Service Commission exam preparation.</p>

      <ul style={{ listStyle: "none", display: "flex", gap: "20px", justifyContent: "center" }}>
        <li>
          <a href="/gk-questions" style={{ color: "blue", textDecoration: "none" }}>Practice GK</a>
        </li>
        <li>
          <a href="/nrb" style={{ color: "blue", textDecoration: "none" }}>NRB</a>
        </li>
        <li>
          <a href="/adhikrit" style={{ color: "blue", textDecoration: "none" }}>Adhikrit</a>
        </li>
        <li>
          <a href="/badhua" style={{ color: "blue", textDecoration: "none" }}>Badhua</a>
        </li>
        </ul>
    </div>
  );
}



