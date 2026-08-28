import { APP_NAME } from './app-meta';

export function App() {
  return (
    <div className="app-shell">
      <header className="app-header">
        <span className="app-mark" aria-hidden="true">
          RF
        </span>
        <span>{APP_NAME}</span>
      </header>
      <main className="app-main">
        <p className="eyebrow">実寸で考える部屋づくり</p>
        <h1>{APP_NAME}</h1>
        <p className="lead">
          部屋と家具の寸法を、ひとつの場所で確かめられます。
        </p>
      </main>
    </div>
  );
}
