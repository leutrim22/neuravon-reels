import type {Pal} from '../brand';
import type {Item} from '../Reel';
export type TplProps = {p: Pal; hook: string[]; body: {title?: string; items: Item[]; footer?: string}};
