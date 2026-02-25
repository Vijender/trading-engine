export function TickerSelector({ tickers, selected, onSelect }) {
  return (
    <div className="flex gap-3 mb-6">
      {tickers.map(t => (
        <button
          key={t}
          onClick={() => onSelect(t)}
          className={`px-4 py-2 rounded-lg border
            ${selected === t ? "bg-blue-600 text-white" : "bg-white text-gray-700"}
          `}
        >
          {t}
        </button>
      ))}
    </div>
  );
}