export function LiquidityHeatmap({ rows }) {
  return (
    <div className="mt-6">
      <h3 className="font-semibold mb-2">Liquidity Heatmap</h3>
      <div className="flex gap-2">
        {rows.map((r, i) => (
          <div
            key={i}
            className="w-12 h-12 rounded-lg flex items-center justify-center text-sm"
            style={{
              backgroundColor: `rgba(0, 128, 255, ${r.liquidity_score / 10})`
            }}
          >
            {r.weeks_out}
          </div>
        ))}
      </div>
    </div>
  );
}