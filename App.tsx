import React, { useState, useEffect } from 'react';
import { View, Text, Button, StyleSheet, ScrollView } from 'react-native';

const API = 'http://YOUR_SERVER_IP:8000';

export default function App() {
  const [status, setStatus] = useState<any>({ running: false, price: 0, trades: [] });

  const call = async (path: string, method = 'POST') => {
    await fetch(`${API}/${path}`, { method });
    refresh();
  };

  const refresh = async () => {
    try {
      const r = await fetch(`${API}/status`);
      setStatus(await r.json());
    } catch (e) { console.log('offline'); }
  };

  useEffect(() => {
    refresh();
    const t = setInterval(refresh, 5000);
    return () => clearInterval(t);
  }, []);

  return (
    <ScrollView contentContainerStyle={s.box}>
      <Text style={s.title}>ربات دنا</Text>
      <Text style={s.line}>وضعیت: {status.running ? 'فعال ✅' : 'غیرفعال ⛔'}</Text>
      <Text style={s.line}>قیمت BTC: {status.price}</Text>

      <Button title="شروع" onPress={() => call('start')} />
      <View style={{ height: 8 }} />
      <Button title="توقف" color="orange" onPress={() => call('stop')} />
      <View style={{ height: 8 }} />
      <Button title="توقف اضطراری" color="red" onPress={() => call('stop')} />

      <Text style={s.title}>تاریخچه</Text>
      {status.trades?.slice(-10).map((t: any, i: number) => (
        <Text key={i} style={s.line}>{t.type} — {t.p || t.r}</Text>
      ))}
    </ScrollView>
  );
}

const s = StyleSheet.create({
  box: { padding: 24, gap: 8 },
  title: { fontSize: 20, fontWeight: 'bold', marginTop: 16 },
  line: { fontSize: 16 },
});
