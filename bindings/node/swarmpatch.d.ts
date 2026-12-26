/** What `status` returns; the integration guide explains every field. */
export interface Status {
  state: 'off' | 'checking' | 'up_to_date' | 'waiting' | 'downloading' | 'ready' | 'error';
  /** If something went wrong, the reason. */
  error: string;
  downloaded: number;
  total: number;
  // While updates are off because the library couldn't be loaded, the fields below are missing.
  version?: string;
  new_version?: string;
  notes?: string;
  critical?: boolean;
  from_server?: number;
  from_peers?: number;
  peers?: number;
  uploaded?: number;
  sharing?: boolean;
  notice?: string;
}

/**
 * Call this first. If a version is waiting to be installed, installs it and reopens the program.
 * If this returns false, updates are off; the `error` field of `status` tells you why.
 */
export function start(app: string, server: string, publicKey: string, dir?: string): boolean;
/** Progress, versions and errors for your interface. */
export function status(): Status;
/** The sharing notice, which you have to show to the user; returned once per installation, then null. */
export function notice(): string | null;
/** Turning sharing off stops uploads immediately; updates still arrive. */
export function setSharing(on: boolean): void;
/** KiB/s; 0 means no limit. */
export function setUploadLimit(kib: number): void;
/** Has a new version been downloaded and verified, and is it waiting to be installed? */
export function ready(): boolean;
/** If this returns true, close the program; it is updated and reopened. */
export function restart(): boolean;
/** Called automatically when the program closes. */
export function stop(): void;
