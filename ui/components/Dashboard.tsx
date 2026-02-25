// components/Dashboard.tsx
import React from "react";
import Link from "next/link";

export default function Dashboard({ data }) {
  return (
      <div className="min-h-screen bg-slate-950 text-slate-50 px-6 py-10">
        <h1 className="text-2xl font-bold mb-6">Best Spreads Dashboard</h1>

        <table className="w-full border-collapse border border-slate-800 text-sm">
          <thead className="bg-slate-900">
            <tr>
              <th className="border border-slate-800 px-3 py-2">Ticker</th>
              <th className="border border-slate-800 px-3 py-2">Price</th>
              <th className="border border-slate-800 px-3 py-2">Spread Type</th>
              <th className="border border-slate-800 px-3 py-2">Best Expiry</th>
              <th className="border border-slate-800 px-3 py-2">Spread (short / long)</th>
              <th className="border border-slate-800 px-3 py-2">Score</th>
              <th className="border border-slate-800 px-3 py-2">Grade</th>
              <th className="border border-slate-800 px-3 py-2">Decision</th>
              <th className="border border-slate-800 px-3 py-2">View</th>
            </tr>
          </thead>

          <tbody>
            {data.map((row) => (
              <tr key={row.ticker} className="hover:bg-slate-800/40">
                <td className="border border-slate-800 px-3 py-2">{row.ticker}</td>
                <td className="border border-slate-800 px-3 py-2">${row.price.toFixed(2)}</td>
                <td className="border border-slate-800 px-3 py-2">{row.best_expiry.option_type_desc}</td>
                <td className="border border-slate-800 px-3 py-2">{row.best_expiry.expiry}</td>
                <td className="border border-slate-800 px-3 py-2">{row.best_expiry.short_strike.toFixed(2)} / {row.best_expiry.long_strike.toFixed(2)}</td>
                <td className="border border-slate-800 px-3 py-2">{row.best_expiry.overall_score.toFixed(2)}</td>
                <td className="border border-slate-800 px-3 py-2">{row.best_expiry.grade}</td>
                <td className="border border-slate-800 px-3 py-2">{row.best_expiry.decision}</td>

                <td className="border border-slate-800 px-3 py-2 text-sky-400">
                  <Link href={`/options/${row.ticker}`}>View →</Link>
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    );
}