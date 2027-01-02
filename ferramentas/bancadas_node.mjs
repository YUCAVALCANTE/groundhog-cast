// Carrega as séries no Node, para conferir as bancadas fora do navegador.
import fs from 'fs';
import path from 'path';
import { fileURLToPath } from 'url';
import * as S from '../js/jogo/series.js';
S.receber(JSON.parse(fs.readFileSync(path.join(path.dirname(fileURLToPath(import.meta.url)), '../conteudo/series.json'), 'utf8')));
export { S };
