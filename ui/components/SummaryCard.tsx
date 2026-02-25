export function SummaryCard({ ticker, price, best }) {

  return (
    <div className="p-6 bg-white rounded-xl shadow-md mb-6">
      <h2 className="text-xl font-semibold mb-2">{ticker}</h2>
      <p className="text-gray-600 mb-4">Price: ${price}</p>

      <div className="border-t pt-4">
        <p className="font-semibold">Spread: {best.option_type_desc} </p>
        <p className="font-semibold">Best Expiry: {best.expiry} ({best.weeks_out} weeks)</p>
        <p>Spread: {best.short_strike} / {best.long_strike}</p>
        <p className="mt-2">
          Overall Trade:  {best.tradable ? (
            <span className="px-2 py-1 rounded-full bg-green-600/30 text-green-300 border border-green-600/40">
              TRADE
            </span>
          ) : (
            <span className="px-2 py-1 rounded-full bg-palermo-danger/20 text-palermo-danger border border-palermo-danger/40">
              Take a Chance
            </span>
          )}
        </p>
        <p>Reason: {best.reason}</p>
      </div>
    </div>
  );
}