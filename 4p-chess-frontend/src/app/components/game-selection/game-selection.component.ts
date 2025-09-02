import { Component, signal, Signal, WritableSignal } from '@angular/core';
import { GameJoinComponent } from '../game-join/game-join.component';
import { GameCreateNewComponent } from '../game-create-new/game-create-new.component';

@Component({
  selector: 'app-game-selection',
  imports: [GameJoinComponent, GameCreateNewComponent],
  templateUrl: './game-selection.component.html',
  styleUrl: './game-selection.component.scss'
})
export class GameSelectionComponent {
  creatingNewGame: WritableSignal<boolean> = signal(false);
  joiningGame: WritableSignal<boolean> = signal(false);

  handleJoinGame(exit?: boolean) {
    if (exit) {
      this.joiningGame.set(false);
    } else {
      this.joiningGame.set(true);
      this.creatingNewGame.set(false);
    }
  }

  handleCreateNewGame(exit?: boolean) {
    if (exit) {
      this.creatingNewGame.set(false);
    } else {
      this.creatingNewGame.set(true);
      this.joiningGame.set(false);
    }
  }
}
