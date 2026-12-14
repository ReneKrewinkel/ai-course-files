export const percentile = (values, p = 95) => {
    if (!Array.isArray(values) || !values.length ||
        !values.every(v => Number.isFinite(v) && v >= 0) ||
        !Number.isFinite(p) || p <= 0 || p > 100) {
        throw new TypeError("Invalid measurement data");
    }
    const ordered = [...values].sort((a, b) => a - b);
    const rank = Math.ceil(p / 100 * ordered.length);
    return ordered[rank - 1];
};
