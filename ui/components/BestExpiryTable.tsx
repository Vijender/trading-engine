import { useRouter } from "next/router";

export function BestExpiryTable({ tickers }) {


  const router = useRouter();

  if (!tickers || !Array.isArray(tickers)) {
    return <div className="p-4 text-palermo-muted">No data</div>;
  }

  const handleRowClick = (ticker) => {
    router.push(`/options/${ticker}`);
  };

  return (
    <div className="overflow-x-auto rounded-xl border border-palermo-accentSoft/30">
      <table className="w-full text-sm">
        <thead>
          <tr className="text-palermo-muted border-b border-palermo-accentSoft/30 bg-palermo-bg/40">
            <th className="py-3 px-4 text-left">Ticker</th>
            <th className="py-3 px-4 text-left">Spread</th>
            <th className="py-3 px-4 text-left">Price</th>
            <th className="py-3 px-4 text-left">Best Expiry</th>
            <th className="py-3 px-4 text-left">Spread</th>
            <th className="py-3 px-4 text-left">Score</th>
            <th className="py-3 px-4 text-left">Grade</th>
            <th className="py-3 px-4 text-left">Decision</th>
          </tr>
        </thead>

        <tbody>
          {tickers.map((t) => {
            const best = t.best_expiry || {};
            const grade = best.grade || "—";
            const decision = best.decision;

            const gradeClassMap = {
              A: "bg-green-600/30 text-green-300 border-green-600/40",
              B: "bg-blue-600/30 text-blue-300 border-blue-600/40",
              C: "bg-yellow-600/30 text-yellow-300 border-yellow-600/40",
              D: "bg-orange-600/30 text-orange-300 border-orange-600/40",
              F: "bg-palermo-danger/20 text-palermo-danger border-palermo-danger/40",
            };

            const gradeClasses =
              gradeClassMap[grade] || "bg-palermo-bg text-palermo-muted border-palermo-accentSoft/40";

            return (
              <tr
                key={t.ticker}
                className="border-b border-palermo-accentSoft/20 hover:bg-palermo-bg cursor-pointer transition"
                onClick={() => handleRowClick(t.ticker)}
              >
                <td className="py-3 px-4 font-semibold"> {t.ticker} </td>
                <td className="py-3 px-4 font-semibold"> {best.option_type_desc} </td>
                <td className="py-3 px-4">
                  {t.price != null ? `$${t.price.toFixed(2)}` : "—"}
                </td>

                <td className="py-3 px-4">
                  {best.expiry || "—"}{" "}
                  <span className="text-palermo-muted">
                    {best.weeks_out != null ? `(${best.weeks_out}w)` : ""}
                  </span>
                </td>

                <td className="py-3 px-4">
                  {best.short_strike != null && best.long_strike != null
                    ? `${best.short_strike}/${best.long_strike}`
                    : "—"}
                </td>

                <td className="py-3 px-4">
                  {best.overall_score != null
                    ? best.overall_score.toFixed(1)
                    : "—"}
                </td>

                <td className="py-3 px-4">
                  <span
                    className={`px-3 py-1 rounded-full text-xs font-semibold border ${gradeClasses}`}
                  >
                    {grade}
                  </span>
                </td>

                <td className="py-3 px-4">
                    <span className="px-3 py-1 rounded-full bg-green-600/30 text-green-300 border border-green-600/40 text-xs font-semibold">
                        {decision}
                    </span>
                </td>
              </tr>
            );
          })}
        </tbody>
      </table>
    </div>
  );
}