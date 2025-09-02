import { ComponentFixture, TestBed } from '@angular/core/testing';

import { GameCreateNewComponent } from './game-create-new.component';

describe('GameCreateNewComponent', () => {
  let component: GameCreateNewComponent;
  let fixture: ComponentFixture<GameCreateNewComponent>;

  beforeEach(async () => {
    await TestBed.configureTestingModule({
      imports: [GameCreateNewComponent]
    })
    .compileComponents();

    fixture = TestBed.createComponent(GameCreateNewComponent);
    component = fixture.componentInstance;
    fixture.detectChanges();
  });

  it('should create', () => {
    expect(component).toBeTruthy();
  });
});
