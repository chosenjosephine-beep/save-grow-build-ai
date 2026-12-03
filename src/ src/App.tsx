import { useState } from 'react';

export default function App() {
  const [active, setActive] = useState('Dashboard');

  const sections = [
    'Dashboard',
    'Save',
    'Grow',
    'Build',
    'AI Assistant',
    'My Goals'
  ];

  return (
    <main className="app">
      <header>
        <h1>SAVE GROW BUILD</h1>
        <p>Financial empowerment for everyone.</p>
      </header>

      <nav>
        {sections.map(section => (
          <button
            key={section}
            onClick={() => setActive(section)}
          >
            {section}
          </button>
        ))}
      </nav>

      <section className="dashboard">
        <h2>{active}</h2>
        <p>Welcome to your financial empowerment journey.</p>

        <div className="cards">
          <article>
            <h3>SAVE</h3>
            <p>Build financial discipline and savings.</p>
          </article>

          <article>
            <h3>GROW</h3>
            <p>Grow your money and opportunities.</p>
          </article>

          <article>
            <h3>BUILD</h3>
            <p>Build assets and long-term wealth.</p>
          </article>
        </div>

        <h3>Your AI Financial Assistant</h3>
        <p>Your intelligent partner for financial empowerment.</p>
      </section>
    </main>
  );
}
