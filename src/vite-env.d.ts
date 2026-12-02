/// <reference types="vite/client" />

interface ImportMetaEnv {
  /** Story 4.6: the commit of the playtest build, set in vite.config.ts. */
  readonly VITE_COMMIT?: string;
}
