
// pages/options/index.tsx

import Dashboard from "../../components/Dashboard";
import { useState, useEffect } from "react";
import { Layout } from "../../components/Layout";
import Link from "next/link";
import { useRouter } from "next/router";

 const API_URL = process.env.NEXT_PUBLIC_API_URL || "http://localhost:8009";

export default function OptionsDashboardPage() {
  // Later: fetch from your backend API



/*   const data = [
    {
      ticker: "SNDK",
      price: 666.49,
      spread: "625/620",
      bestExpiry: "2026-03-13",
      score: 7.2,
      grade: "B",
      decision: "SKIP",
    },
    {
      ticker: "AMD",
      price: 196.6,
      spread: "180/175",
      bestExpiry: "2026-03-27",
      score: 9.9,
      grade: "A",
      decision: "SKIP",
    },
    {
      ticker: "NVDA",
      price: 191.55,
      spread: "205/210",
      bestExpiry: "2026-04-02",
      score: 10.0,
      grade: "A",
      decision: "SKIP",
    },
  ]; */


  const [data, setData] = useState(null);
  const router = useRouter();
  useEffect(() => {
    fetch(`${API_URL}/api/spreads`)
      .then(res => res.json())
      .then(setData);
  }, []);

  if (!data) return <Layout>Loading ...</Layout>;

  return <Dashboard data={data.tickers} />;
}

/*


import { useState, useEffect } from "react";
import { Layout } from "../../components/Layout";
import Link from "next/link";
import { useRouter } from "next/router";
import { BestExpiryTable } from "../../components/BestExpiryTable";

const API_URL = process.env.NEXT_PUBLIC_API_URL || "http://localhost:8009";

export default function OptionsDashboard() {
  const [data, setData] = useState(null);
  const router = useRouter();
  useEffect(() => {
    fetch(`${API_URL}/api/spreads`)
      .then(res => res.json())
      .then(setData);
  }, []);

  if (!data) return <Layout>Loading ...</Layout>;

  return (
    <Layout>
      <h1 className="text-xl font-semibold mb-6">Options Radar</h1>

      <BestExpiryTable tickers={data.tickers} onSelect={(row) => router.push(`/options/${row.ticker}`)} />
    </Layout>
  );
}
 */

