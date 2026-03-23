export function ComparisonTable({ rows, onSelect }) {
  return (
     <table className="w-full text-left border-collapse">
      <thead>
        <tr className="border-b">
          <th>Spread</th>
          <th>Expiry</th>
          <th>Wk</th>
          <th>Strike</th>
          <th>OTM%</th>
          <th>Credit</th>
          <th>R/R</th>
          <th>Liq</th>
          <th>Score</th>
          <th className="px-3 py-2 text-left text-xs font-semibold text-palermo-muted uppercase tracking-wider">
            Decision
          </th>

        </tr>
      </thead>
      <tbody>
        {rows.map((r, i) => (
          <tr
            key={i}
            onClick={() => onSelect(r)}
            className="border-b hover:bg-gray-50 cursor-pointer"
          >
            <td>{r.option_type_desc}</td>
            <td>{r.expiry}</td>
            <td>{r.weeks_out}</td>
            <td>{r.short_strike}/{r.long_strike}</td>
            <td>{r.otm_percent.toFixed(2)}</td>
            <td>{r.credit.toFixed(2)}</td>
            <td>{r.risk_reward.toFixed(2)}</td>
            <td>{r.liquidity_score.toFixed(1)}</td>
            <td>{r.overall_score.toFixed(1)}</td>
            <td className="px-3 py-2">
              <span className="px-2 py-1 text-xs rounded-full bg-green-600/30 text-green-300 border border-green-600/40">
               {r.decision}
               </span>
            </td>

           </tr>
        ))}
      </tbody>
    </table>
  );
}