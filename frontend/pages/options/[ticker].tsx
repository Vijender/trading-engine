import { useRouter } from "next/router";
import { useEffect, useState } from "react";
import { Layout } from "../../components/Layout";
import { SummaryCard } from "../../components/SummaryCard";
import { ComparisonTable } from "../../components/ComparisonTable";
import { DecisionBreakdown } from "../../components/DecisionBreakdown";
import { SpreadDetail } from "../../components/SpreadDetail";
import { LiquidityHeatmap } from "../../components/LiquidityHeatmap";

const API_URL = process.env.NEXT_PUBLIC_API_URL || "http://localhost:8009";
console.log("PAGE LOADED");

export default function TickerDetail() {

  console.log("PAGE LOADED INSIDE");

  const router = useRouter();
  const { ticker } = router.query;

  console.log("ROUTER QUERY:", router.query);
  console.log("TICKER:", ticker);

  const [data, setData] = useState(null);
  const [tab, setTab] = useState("best");
  const [selectedSpread, setSelectedSpread] = useState(null);

  useEffect(() => {
    if (!ticker) return;

    fetch(`${API_URL}/api/spreads/${ticker}`)
      .then((res) => res.json())
      .then((json) => {
        console.log("Loaded ticker data:", json);
        setData(json);
      })
      .catch((err) => console.error("Fetch error:", err));
  }, [ticker]);

  if (!data) return <Layout>Loading...</Layout>;

  const best = data.best_expiry || {};

  return (
    <Layout>
      <h1 className="text-xl font-semibold mb-4">{data.ticker}</h1>

      {/* Tabs */}
      <div className="flex gap-4 mb-6 border-b border-palermo-accentSoft/30 pb-2">
        <button
          className={tab === "best" ? "tab-active" : "tab"}
          onClick={() => setTab("best")}
        >
          Best Expiry
        </button>

        <button
          className={tab === "all" ? "tab-active" : "tab"}
          onClick={() => setTab("all")}
        >
          All Expiries
        </button>
      </div>

      {/* Best Expiry Tab */}
      {tab === "best" && (
        <>
          <SummaryCard ticker={data.ticker} price={data.price} best={best} />
          <DecisionBreakdown spread={best} />
        </>
      )}

      {/* All Expiries Tab */}
      {tab === "all" && (
        <>
          <ComparisonTable
            rows={data.comparison_table || []}
            onSelect={setSelectedSpread}
          />
          <LiquidityHeatmap rows={data.comparison_table || []} />
          <DecisionBreakdown spread={selectedSpread || best} />
        </>
      )}

      <SpreadDetail
        spread={selectedSpread}
        onClose={() => setSelectedSpread(null)}
      />
    </Layout>
  );
}