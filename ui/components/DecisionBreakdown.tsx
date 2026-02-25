export function DecisionBreakdown({ spread }) {
  if (!spread) return null;

  const checks = [
    {
     label: "OTM Threshold",
     value: spread.otm_percent != null
       ? `${spread.otm_percent.toFixed(2)}%`
       : "—",
     pass: spread.otm_percent >= 5,
     reason: spread.otm_percent >= 5
       ? "OTM is above minimum threshold"
       : `OTM too low (${spread.otm_percent?.toFixed(2) ?? "—"}% < 5%)`
    },
    {
      label: "Risk / Reward",
      value: spread.risk_reward?.toFixed(2),
      pass: spread.risk_reward <= 4,
      reason: spread.risk_reward <= 4
        ? "Risk/Reward acceptable"
        : `Risk/Reward too high (${spread.risk_reward?.toFixed(2)} > 4)`
    },
    {
      label: "Liquidity Score",
      value: spread.liquidity_score?.toFixed(1),
      pass: spread.liquidity_score >= 4,
      reason: spread.liquidity_score >= 4
        ? "Liquidity is sufficient"
        : `Liquidity too low (${spread.liquidity_score?.toFixed(1)} < 4)`
    },
    {
      label: "Credit",
      value: `$${spread.credit?.toFixed(2)}`,
      pass: spread.credit >= 1.0,
      reason: spread.credit >= 1.0
        ? "Credit is acceptable"
        : `Credit too low (${spread.credit?.toFixed(2)} < $1.00)`
    }
  ];

  return (
    <div className="mt-6 p-6 bg-palermo-card rounded-xl border border-palermo-accentSoft/30">
      <h3 className="text-palermo-accent font-semibold mb-4 text-sm">
        Decision Breakdown
      </h3>

      {/* Final Decision Badge */}
      <div className="mb-4">

          <span className="px-3 py-1 rounded-full bg-green-600/30 text-green-300 border border-green-600/40 text-xs font-semibold">
            {spread.decision}
          </span>
      </div>

      {/* Rule Checks */}
      <div className="space-y-3">
        {checks.map((c, i) => (
          <div
            key={i}
            className="flex justify-between items-center p-3 rounded-lg bg-palermo-bg border border-palermo-accentSoft/20"
          >
            <div>
              <p className="text-sm font-medium">{c.label}</p>
              <p className="text-xs text-palermo-muted">{c.reason}</p>
            </div>

            <span
              className={`px-3 py-1 rounded-full text-xs font-semibold ${
                c.pass
                  ? "bg-green-600/30 text-green-300 border border-green-600/40"
                  : "bg-palermo-danger/20 text-palermo-danger border border-palermo-danger/40"
              }`}
            >
              {c.pass ? "PASS" : "FAIL"}
            </span>
          </div>
        ))}
      </div>
    </div>
  );
}