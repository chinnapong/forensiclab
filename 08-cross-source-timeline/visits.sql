-- Visits in order, with the time of the browser in UTC as recorded
SELECT v.id,
  datetime(v.visit_time/1000000-11644473600,
           'unixepoch'),
  substr(u.url, 9)
FROM visits v JOIN urls u ON u.id = v.url
ORDER BY v.visit_time;
