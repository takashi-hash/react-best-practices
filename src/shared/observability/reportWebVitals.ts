import { onCLS, onINP, onLCP, type Metric } from "web-vitals";

export function reportWebVitals() {
  const report = ({ name, value }: Metric) => console.debug(name, value);
  onCLS(report);
  onLCP(report);
  onINP(report);
}
