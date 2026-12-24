import React, { useState, useEffect } from 'react';
import { View, Text, Button, StyleSheet, ScrollView, TextInput } from 'react-native';

export default function ControlPanel() {
  const [api, setApi] = useState('http://192.168.1.10:8000');
  const [status, setStatus] = useState<any>({ running: false, price: 0, trades: [] });
  const [err, setErr] = useState('');

  const refresh = async () => {
    try {
      const r = await fetch(`${api}/status`);
      setStatus(await r.json());
      setErr('');
    } catch { setErr('اتصال قطع'); }
  };

  const call = async (path: string) => {
    try {
      await fetch(`${api}/${path}`, { method: 'POST' });
      refresh();
    } catch { setErr('اتصال قطع'); }
  };

  useEffect(() => {
    refresh();
    const t = setInterval(refresh, 3000);
    return () => clearInterval(t);
  }, [api]);

  return (
    <ScrollView contentContainerStyle={s.box}>
      <Text style={s.title}>ربات دنا</Text>
      <TextInput style={s.input} value={api} onChangeText={setApi} placeholder="http://IP:8000" />
      {err ? <Text style={{ color: 'red' }}>{err}</Text> : null}

      <Text style={s.line}>وضعیت: {status.running ? 'فعال ✅' : 'غیرفعال ⛔'}</Text>
      <Text style={s.line}>قیمت: {status.price}</Text>
      <Text style={s.line}>RSI: {status.rsi} | Score: {status.score} | اعتماد: {status.confidence}%</Text>

      <Button title="شروع" onPress={() => call('start')} />
      <View style={{ height: 8 }} />
      <Button title="توقف" color="orange" onPress={() => call('stop')} />
      <View style={{ height: 8 }} />
      <Button title="توقف اضطراری" color="red" onPress={() => call('stop')} />

      <Text style={s.title}>آخرین معاملات</Text>
      {status.trades?.slice(-10).map((t: any, i: number) => (
        <Text key={i} style={s.line}>
          {t.type === 'open' ? `باز ${t.side} @ ${t.entry}` : `بسته @ ${t.price}`}
        </Text>
      ))}
    </ScrollView>
  );
}

const s = StyleSheet.create({
  box: { padding: 24, gap: 8 },
  title: { fontSize: 20, fontWeight: 'bold', marginTop: 16 },
  line: { fontSize: 15 },
  input: { borderWidth: 1, borderColor: '#ccc', padding: 10, borderRadius: 6 },
});
