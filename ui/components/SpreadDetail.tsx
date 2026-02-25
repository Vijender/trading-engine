export function SpreadDetail({ spread, onClose }) {
  if (!spread) return null;

  return (
    <div className="fixed bottom-0 left-0 right-0 bg-white p-6 shadow-xl border-t">
      <button onClick={onClose} className="float-right text-gray-500">Close</button>

      <h3 className="text-lg font-semibold mb-4">
        Spread Details — {spread.expiry}
      </h3>

      <div className="grid grid-cols-2 gap-4">
        <p>Credit Spread : {spread.option_type_desc}</p>
        <p>Short Strike: {spread.short_strike}</p>
        <p>Long Strike: {spread.long_strike}</p>
        <p>Credit: ${spread.credit}</p>
        <p>Max Loss: ${spread.max_loss}</p>
        <p>Risk/Reward: {spread.rr}</p>
        <p>OTM: {spread.otm}%</p>
        <p>Liquidity: {spread.liquidity_score}</p>
        <p>Score: {spread.overall_score}</p>
      </div>
    </div>
  );
}