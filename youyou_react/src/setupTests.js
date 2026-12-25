// React's act() uses this flag to wait for state updates in jsdom.
globalThis.IS_REACT_ACT_ENVIRONMENT = true;

Object.defineProperty(window, "matchMedia", {
    configurable: true,
    value: (media) => ({
        media, matches: false,
        addListener() {}, removeListener() {},
        addEventListener() {}, removeEventListener() {},
    }),
});
